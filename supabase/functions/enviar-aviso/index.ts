// Supabase Edge Function: enviar-aviso
// Publica un aviso (lo ve todo el plantel en Inicio) y manda la notificación a cada celular que la activó.
// Secretos necesarios (Edge Functions → Secrets): VAPID_PUBLIC y VAPID_PRIVATE.
// En la configuración de la función, desactivar "Verify JWT" (la app manda el PIN de admin).
import webpush from "npm:web-push@3.6.7";
import { createClient } from "npm:@supabase/supabase-js@2";

const ADMIN_HASH = "83e8822b33be4a6c7cb88716a92d38fd481b79f991ca5d5f8e6fdf908c3c1a9e"; // sha256("martona-admin:" + PIN)
const cors = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
};
const json = (b: unknown, s = 200) => new Response(JSON.stringify(b), { status: s, headers: { ...cors, "Content-Type": "application/json" } });

async function sha256(t: string) {
  const d = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(t));
  return Array.from(new Uint8Array(d)).map((b) => b.toString(16).padStart(2, "0")).join("");
}

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: cors });
  try {
    const { pin, titulo, texto, prueba, endpoint, accion, imagen } = await req.json();
    if (accion === "clave") return json({ publicKey: Deno.env.get("VAPID_PUBLIC") || null, version: "imagen-2" });
    if ((await sha256("martona-admin:" + (pin || ""))) !== ADMIN_HASH) return json({ error: "PIN incorrecto" }, 401);
    const t = String(titulo || "").trim().slice(0, 80), x = String(texto || "").trim().slice(0, 400);
    const img = /^https:\/\/\S+$/.test(String(imagen || "")) ? String(imagen).slice(0, 500) : null;
    if (!t) return json({ error: "Falta el título" }, 400);

    const sb = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
    webpush.setVapidDetails("mailto:gcovetta@users.noreply.github.com", Deno.env.get("VAPID_PUBLIC")!, Deno.env.get("VAPID_PRIVATE")!);

    let aviso = null;
    if (!prueba) {
      const { data, error } = await sb.from("avisos").insert({ titulo: t, texto: x, imagen: img }).select().single();
      if (error) throw error;
      aviso = data;
    }
    let q = sb.from("push_subs").select("endpoint,p256dh,auth");
    if (prueba) q = q.eq("endpoint", String(endpoint || ""));
    const { data: subs, error: e2 } = await q;
    if (e2) throw e2;

    const payload = JSON.stringify({ title: t, body: x, image: img || undefined, tag: aviso ? "aviso-" + aviso.id : "prueba", url: "./?aviso=" + (aviso?.id ?? "") + (img ? "&img=" + encodeURIComponent(img) : "") });
    let ok = 0, fail = 0;
    await Promise.all((subs || []).map(async (s) => {
      try {
        await webpush.sendNotification({ endpoint: s.endpoint, keys: { p256dh: s.p256dh, auth: s.auth } }, payload, { TTL: 60 * 60 * 24, urgency: "high" });
        ok++;
      } catch (e) {
        fail++;
        const code = (e as { statusCode?: number }).statusCode;
        if (code === 404 || code === 410) await sb.from("push_subs").delete().eq("endpoint", s.endpoint);
      }
    }));
    return json({ ok, fail, total: (subs || []).length, aviso });
  } catch (e) {
    return json({ error: String((e as Error).message || e) }, 500);
  }
});
