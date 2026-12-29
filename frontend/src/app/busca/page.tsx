"use client";

import { Suspense, useEffect, useState } from "react";
import Link from "next/link";
import { useSearchParams } from "next/navigation";
import { Search } from "lucide-react";

const API = (process.env.NEXT_PUBLIC_API_URL || "https://guapimirim-portal.onrender.com").replace(/\/$/, "");

function normalizar(t: string) {
    return (t || "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
}

const FONTES = [
    { rota: "turismo", secao: "Atrações", link: (x: any) => `/turismo/${x.slug}` },
    { rota: "gastronomia", secao: "Onde comer", link: () => "/gastronomia" },
    { rota: "hospedagem", secao: "Onde dormir", link: () => "/hospedagem" },
    { rota: "comercio", secao: "Comércio local", link: () => "/comercio" },
    { rota: "guias", secao: "Guias", link: () => "/guias" },
    { rota: "agencias", secao: "Agências", link: () => "/guias" },
];

function Resultados() {
    const params = useSearchParams();
    const q = params.get("q") || "";
    const [resultados, setResultados] = useState<any[]>([]);
    const [carregando, setCarregando] = useState(true);

    useEffect(() => {
        async function buscar() {
            setCarregando(true);
            const termo = normalizar(q);
            const achados: any[] = [];
            await Promise.all(FONTES.map(async (f) => {
                try {
                    const r = await fetch(`${API}/api/${f.rota}/`);
                    const dados = await r.json();
                    (Array.isArray(dados) ? dados : []).forEach((x: any) => {
                        const texto = normalizar([x.nome, x.bairro, x.especialidade, x.subcategoria, x.categoria, x.introducao, x.descricao].filter(Boolean).join(" "));
                        if (termo && texto.includes(termo)) achados.push({ ...x, secao: f.secao, href: f.link(x) });
                    });
                } catch {}
            }));
            setResultados(achados);
            setCarregando(false);
        }
        buscar();
    }, [q]);

    return (
        <main className="min-h-screen bg-[#f7f5ef] px-4 py-10">
            <div className="max-w-4xl mx-auto">
                <h1 className="text-3xl font-black text-emerald-950 flex items-center gap-3"><Search /> Resultados para “{q}”</h1>
                {carregando ? (
                    <p className="mt-8 font-bold text-emerald-900/70">Buscando no Guia...</p>
                ) : resultados.length === 0 ? (
                    <p className="mt-8 font-bold text-emerald-900/70">Nada encontrado para esse termo. Tente outra palavra, como cachoeira, pizza ou pousada.</p>
                ) : (
                    <div className="mt-8 grid gap-4">
                        {resultados.map((r, i) => (
                            <Link key={i} href={r.href} className="block bg-white rounded-3xl p-5 shadow-sm hover:shadow-md transition-shadow">
                                <span className="text-[10px] font-black uppercase tracking-widest text-emerald-600">{r.secao}</span>
                                <h2 className="text-xl font-black text-emerald-950">{r.nome}</h2>
                                <p className="text-sm font-bold text-emerald-900/60">{r.bairro || r.especialidade || r.subcategoria || ""}</p>
                            </Link>
                        ))}
                    </div>
                )}
            </div>
        </main>
    );
}

export default function BuscaPage() {
    return (
        <Suspense fallback={<p className="p-10 font-bold">Carregando...</p>}>
            <Resultados />
        </Suspense>
    );
}
