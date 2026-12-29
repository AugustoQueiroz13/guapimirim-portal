import { MetadataRoute } from "next";

const API_URL = (process.env.NEXT_PUBLIC_API_URL || "https://guapimirim-portal.onrender.com").replace(/\/$/, "");
const BASE = "https://guiaguapimirim.com.br";

async function slugs(rota: string): Promise<string[]> {
    try {
        const res = await fetch(`${API_URL}/api/${rota}/`, { cache: "no-store" });
        const dados = await res.json();
        return (Array.isArray(dados) ? dados : []).map((x: any) => x.slug).filter(Boolean);
    } catch {
        return [];
    }
}

export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
    const fixas = ["", "/turismo", "/gastronomia", "/hospedagem", "/comercio", "/guias", "/anuncie", "/a-cidade", "/como-chegar", "/horarios", "/telefones-uteis"];
    const [turismo, gastronomia, hospedagem, comercio] = await Promise.all([
        slugs("turismo"), slugs("gastronomia"), slugs("hospedagem"), slugs("comercio"),
    ]);
    return [
        ...fixas.map((rota) => ({ url: `${BASE}${rota}`, changeFrequency: "weekly" as const, priority: rota === "" ? 1 : 0.8 })),
        ...turismo.map((slug) => ({ url: `${BASE}/turismo/${slug}`, changeFrequency: "weekly" as const, priority: 0.9 })),
        ...[...gastronomia, ...hospedagem, ...comercio].map((slug) => ({ url: `${BASE}/${slug}`, changeFrequency: "weekly" as const, priority: 0.7 })),
    ];
}
