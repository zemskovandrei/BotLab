// Все старые адреса (botlab.arrive.com.ge, *.workers.dev) — постоянная переадресация на основной домен.
const MAIN = "botumi.arrive.com.ge";
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.hostname !== MAIN) {
      url.hostname = MAIN;
      url.protocol = "https:";
      url.port = "";
      return Response.redirect(url.toString(), 301);
    }
    return env.ASSETS.fetch(request);
  },
};
