import { Metadata } from "next";
import PontoDetalheClient from "./PontoDetalheClient";

const API_URL = (process.env.NEXT_PUBLIC_API_URL || "https://guapimirim-portal.onrender.com").replace(/\/$/, "");

export async function generateMetadata({ params }: { params: Promise<{ slug: string }> }): Promise<Metadata> {
    const { slug } = await params;
    try {
        const res = await fetch(`${API_URL}/api/turismo/?slug=${slug}`, { cache: "no-store" });
        const dados = await res.json();
        const ponto = Array.isArray(dados) ? dados[0] : dados;
        if (!ponto) throw new Error("não encontrado");
        const titulo = `${ponto.nome} em Guapimirim`;
        const descricao = ponto.introducao || `Conheça ${ponto.nome}, em Guapimirim, na Terra do Dedo de Deus. Como chegar, regras de acesso e dicas no Guia Guapimirim.`;
        return {
            title: titulo,
            description: descricao,
            alternates: { canonical: `https://guiaguapimirim.com.br/turismo/${slug}` },
            openGraph: {
                title: titulo,
                description: descricao,
                url: `https://guiaguapimirim.com.br/turismo/${slug}`,
                images: ponto.foto ? [{ url: `https://guiaguapimirim.com.br/api/og?foto=${encodeURIComponent(ponto.foto)}&titulo=${encodeURIComponent(ponto.nome)}`, width: 1200, height: 630, alt: ponto.nome }] : undefined,
                type: "website",
            },
            twitter: {
                card: "summary_large_image",
                title: titulo,
                description: descricao,
                images: ponto.foto ? [`https://guiaguapimirim.com.br/api/og?foto=${encodeURIComponent(ponto.foto)}&titulo=${encodeURIComponent(ponto.nome)}`] : undefined,
            },
        };
    } catch {
        return { title: "Atração em Guapimirim" };
    }
}

export default function Page() {
    return <PontoDetalheClient />;
}
