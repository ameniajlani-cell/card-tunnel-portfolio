import { createFileRoute, redirect } from "@tanstack/react-router";

// The museum is a self-contained three.js page served from public/musee.
export const Route = createFileRoute("/")({
  beforeLoad: () => {
    throw redirect({ href: "/musee/index.html" });
  },
  head: () => ({ meta: [{ title: "Musée 2046 — La Nuit de l’Info 2026" }] }),
});
