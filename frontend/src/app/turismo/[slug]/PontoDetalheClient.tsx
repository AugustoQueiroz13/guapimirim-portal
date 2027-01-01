"use client";

import { useEffect, useState } from "react";
import { useParams } from "next/navigation";
import { MapPin, Navigation, ArrowLeft, Clock, Ticket, Mountain, Compass, AlertTriangle, ExternalLink, UtensilsCrossed, BedDouble } from "lucide-react";
import Link from "next/link";
import GaleriaLightbox from "../../../components/GaleriaLightbox";
import CompartilharReportar from "../../../components/CompartilharReportar";

const ROTULOS_TIPO: Record<string, string> = {
    POCO_CACHOEIRA: "Poço / Cachoeira",
    TRILHA: "Trilha",
    PICO_MONTANHA: "Pico / Montanha",
    MIRANTE: "Mirante",
    RIO: "Rio",
    PARQUE: "Parque / Área Protegida",
    HISTORICO: "Histórico / Cultural",
    PASSEIO: "Passeio",
};

const ROTULOS_DIFICULDADE: Record<string, string> = {
    LEVE: "Leve",
    MODERADO: "Moderado",
    DIFICIL: "Difícil",
    TECNICO: "Técnico",
};

const ROTULOS_GUIA: Record<string, string> = {
    NAO: "Não precisa de guia",
    RECOMENDADO: "Guia recomendado",
    OBRIGATORIO: "Guia obrigatório na prática",
};

export default function PontoDetalhePage() {
    const params = useParams();
    const [ponto, setPonto] = useState<any>(null);
    const [perto, setPerto] = useState<{ comer: any[]; dormir: any[] }>({ comer: [], dormir: [] });
    const [profissionais, setProfissionais] = useState<any[]>([]);
    const [fotoAberta, setFotoAberta] = useState<number | null>(null);

    useEffect(() => {
        const apiUrl = (process.env.NEXT_PUBLIC_API_URL || "http://127.0.0.1:8000").replace(/\/$/, "");
        fetch(`${apiUrl}/api/turismo/?slug=${params.slug}`)
            .then(res => res.json())
            .then(data => {
                const atual = data[0];
                setPonto(atual);
                if (!atual) return;
                const distanciaKm = (x: any) => {
                    if (!atual.latitude || !atual.longitude || !x.latitude || !x.longitude) return null;
                    const rad = (v: number) => v * Math.PI / 180;
                    const dLat = rad(Number(x.latitude) - Number(atual.latitude));
                    const dLon = rad(Number(x.longitude) - Number(atual.longitude));
                    const a = Math.sin(dLat / 2) ** 2 + Math.cos(rad(Number(atual.latitude))) * Math.cos(rad(Number(x.latitude))) * Math.sin(dLon / 2) ** 2;
                    return 6371 * 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a));
                };
                const ordenar = (lista: any[]) => [...lista]
                    .map((x: any) => ({ ...x, distancia: distanciaKm(x) }))
                    .filter((x: any) => x.distancia !== null)
                    .sort((a: any, b: any) => {
                        const faixa = (x: any) => Math.floor(x.distancia / 1.5);
                        return faixa(a) - faixa(b) || Number(b.destaque) - Number(a.destaque) || a.distancia - b.distancia;
                    }).slice(0, 3);
                Promise.all([
                    fetch(`${apiUrl}/api/gastronomia/`).then(r => r.json()).catch(() => []),
                    fetch(`${apiUrl}/api/hospedagem/`).then(r => r.json()).catch(() => []),
                ]).then(([gastro, hosp]) => setPerto({ comer: ordenar(gastro), dormir: ordenar(hosp) }));
                Promise.all([
                    fetch(`${apiUrl}/api/guias/?atracao=${params.slug}`).then(r => r.json()).catch(() => []),
                    fetch(`${apiUrl}/api/agencias/?atracao=${params.slug}`).then(r => r.json()).catch(() => []),
                ]).then(([g, a]) => setProfissionais([
                    ...(Array.isArray(g) ? g.map((x: any) => ({ ...x, tipoProf: "Guia" })) : []),
                    ...(Array.isArray(a) ? a.map((x: any) => ({ ...x, tipoProf: "Agência" })) : []),
                ]));
            });
    }, [params.slug]);

    if (!ponto) return <div className="pt-40 text-center font-black uppercase">Carregando detalhes...</div>;

    const temCoordenadas = ponto.latitude && ponto.longitude;
    const mapaEmbed = temCoordenadas
        ? `https://maps.google.com/maps?q=${ponto.latitude},${ponto.longitude}&t=&z=15&ie=UTF8&iwloc=&output=embed`
        : `https://maps.google.com/maps?q=${encodeURIComponent(ponto.endereco + ", Guapimirim RJ")}&t=&z=15&ie=UTF8&iwloc=&output=embed`;
    const mapaRota = temCoordenadas
        ? `https://www.google.com/maps/dir/?api=1&destination=${ponto.latitude},${ponto.longitude}`
        : `https://www.google.com/maps/dir/?api=1&destination=${encodeURIComponent(ponto.endereco + ", Guapimirim RJ")}`;

    const ficha = [
        ponto.dificuldade && { icon: Mountain, rotulo: "Dificuldade", valor: ROTULOS_DIFICULDADE[ponto.dificuldade] || ponto.dificuldade },
        ponto.tempo_visita && { icon: Clock, rotulo: "Tempo de visita", valor: ponto.tempo_visita },
        ponto.distancia_trilha && { icon: Compass, rotulo: "Distância", valor: ponto.distancia_trilha },
        ponto.custo_acesso && { icon: Ticket, rotulo: "Custo de acesso", valor: ponto.custo_acesso },
        ponto.horario_funcionamento && { icon: Clock, rotulo: "Horário", valor: ponto.horario_funcionamento },
        ponto.precisa_guia && { icon: Compass, rotulo: "Guia", valor: ROTULOS_GUIA[ponto.precisa_guia] || ponto.precisa_guia },
        ponto.melhor_epoca && { icon: Clock, rotulo: "Melhor época", valor: ponto.melhor_epoca },
    ].filter(Boolean) as any[];

    return (
        <main className="min-h-screen bg-[#F8FAF9] pb-20">
            <div className="h-[70vh] relative overflow-hidden rounded-b-[5rem] shadow-2xl">
                <img src={ponto.foto} className="w-full h-full object-cover" alt={ponto.nome} />
                <div className="absolute inset-0 bg-gradient-to-t from-[#1B3022] via-[#1B3022]/20 to-transparent"></div>
                <div className="absolute bottom-16 left-0 w-full px-6 text-center">
                    <Link href="/turismo" className="inline-flex items-center gap-2 text-emerald-400 font-black text-[10px] uppercase tracking-widest mb-4 hover:text-white transition-colors">
                        <ArrowLeft size={14} /> Voltar para Turismo
                    </Link>
                    <h1 className="text-white text-5xl md:text-8xl font-black uppercase tracking-tighter leading-none">{ponto.nome}</h1>
                    {ponto.tipo && (
                        <span className="inline-block mt-4 bg-emerald-500 text-white px-4 py-1 rounded-full text-[10px] font-black uppercase tracking-widest">
                            {ROTULOS_TIPO[ponto.tipo] || ponto.tipo}
                        </span>
                    )}
                </div>
            </div>
            {ponto.credito_foto && (
                <p className="max-w-4xl mx-auto px-6 pt-2 text-right text-[10px] text-gray-400">{ponto.credito_foto}</p>
            )}

            <div className="max-w-4xl mx-auto px-6 -mt-10 relative z-10 space-y-12">
                <div className="bg-white p-12 rounded-[4rem] shadow-2xl border border-emerald-50 space-y-8">
                    <div className="border-b border-emerald-50 pb-6 space-y-1">
                        <p className="flex items-center gap-2 text-emerald-600 font-black text-[10px] uppercase tracking-widest">
                            <MapPin size={14} /> Onde fica
                        </p>
                        <p className="text-[#1B3022] font-black text-lg leading-snug">
                            {ponto.endereco || ponto.bairro}
                            {ponto.endereco && ponto.bairro && !ponto.endereco.includes(ponto.bairro) && (
                                <span className="text-gray-500 font-bold text-sm"> · {ponto.bairro}, Guapimirim</span>
                            )}
                        </p>
                    </div>

                    {ficha.length > 0 && (
                        <div className="grid grid-cols-2 md:grid-cols-3 gap-4">
                            {ficha.map((item) => (
                                <div key={item.rotulo} className="bg-emerald-50 rounded-3xl p-5 space-y-1">
                                    <p className="flex items-center gap-2 text-emerald-600 font-black text-[10px] uppercase tracking-widest">
                                        <item.icon size={14} /> {item.rotulo}
                                    </p>
                                    <p className="text-[#1B3022] font-bold text-sm">{item.valor}</p>
                                </div>
                            ))}
                        </div>
                    )}

                    {ponto.alerta_seguranca && (
                        <div className="bg-amber-50 border border-amber-200 rounded-[2rem] p-6 flex gap-3">
                            <AlertTriangle className="text-amber-600 flex-shrink-0" />
                            <p className="text-amber-900 font-medium text-sm">{ponto.alerta_seguranca}</p>
                        </div>
                    )}

                    <div className="prose prose-emerald max-w-none text-gray-600 leading-relaxed text-lg text-justify whitespace-pre-line">
                        <h2 className="text-[#1B3022] font-black text-3xl uppercase tracking-tighter mb-4">Sobre o local</h2>
                        {ponto.descricao_completa}
                    </div>

                    <div className="bg-emerald-50 p-10 rounded-[3rem] space-y-4">
                        <h3 className="text-[#1B3022] font-black text-xl uppercase tracking-tighter flex items-center gap-2">
                            <Navigation className="text-emerald-600" /> Como Chegar
                        </h3>
                        <p className="text-gray-600 font-medium italic whitespace-pre-line">{ponto.como_chegar}</p>
                        <div className="overflow-hidden rounded-[2rem] border border-emerald-100">
                            <iframe src={mapaEmbed} className="w-full h-72" loading="lazy" title={`Mapa de ${ponto.nome}`} />
                        </div>
                        <a href={mapaRota} target="_blank" rel="noopener noreferrer" className="inline-flex items-center gap-2 bg-[#1B3022] text-white px-6 py-3 rounded-full font-black text-[10px] uppercase tracking-widest hover:bg-emerald-500 transition-colors">
                            <Navigation size={14} /> Abrir no Google Maps
                        </a>
                    </div>

{(ponto.foto || (ponto.album && ponto.album.length > 0)) && (
                        <div className="space-y-4">
                            <h2 className="text-2xl font-black text-emerald-950">Galeria de fotos</h2>
                            <div className="grid grid-cols-2 md:grid-cols-3 gap-4">
                                {[{ arquivo: ponto.foto }, ...(ponto.album || [])].filter((f: any) => f.arquivo || f).map((f: any, i: number) => (
                                    <button key={i} onClick={() => setFotoAberta(i)} className="overflow-hidden rounded-3xl">
                                        <img src={f.arquivo || f} alt={`${ponto.nome} foto ${i + 1}`} className="h-48 w-full object-cover hover:scale-105 transition-transform duration-500" />
                                    </button>
                                ))}
                            </div>
                        </div>
                    )}

                    {(ponto.regras_acesso || ponto.link_oficial) && (
                        <div className="space-y-3">
                            <h3 className="text-[#1B3022] font-black text-xl uppercase tracking-tighter">Regras de acesso</h3>
                            
                    {ponto.regras_acesso && <p className="text-gray-600 font-medium whitespace-pre-line">{ponto.regras_acesso}</p>}
                            {ponto.link_oficial && (
                                <a href={ponto.link_oficial} target="_blank" rel="noopener noreferrer" className="inline-flex items-center gap-2 text-emerald-600 font-black text-[10px] uppercase tracking-widest hover:underline">
                                    <ExternalLink size={14} /> Página oficial e regras atualizadas
                                </a>
                            )}
                        </div>
                    )}

                    {ponto.ultima_conferencia && (
                        <p className="text-gray-400 text-xs font-medium">
                            Informações conferidas em {new Date(ponto.ultima_conferencia + "T12:00:00").toLocaleDateString("pt-BR", { month: "2-digit", year: "numeric" })}. Regras e horários podem mudar, confirme antes de ir.
                        </p>
                    )}
                </div>

                {ponto.relacionadas?.length > 0 && (
                    <section className="space-y-6">
                        <h2 className="text-[#1B3022] font-black text-3xl uppercase tracking-tighter">Continue explorando</h2>
                        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                            {ponto.relacionadas.map((rel: any) => (
                                <Link key={rel.id} href={`/turismo/${rel.slug}`} className="bg-white rounded-[2.5rem] overflow-hidden shadow-xl border border-emerald-50 group hover:-translate-y-1 transition-all">
                                    {rel.foto && <img src={rel.foto} alt={rel.nome} className="h-40 w-full object-cover group-hover:scale-105 transition-transform duration-500" />}
                                    <div className="p-6 space-y-1">
                                        <p className="text-[9px] font-black text-emerald-600 uppercase tracking-widest">{ROTULOS_TIPO[rel.tipo] || rel.bairro}</p>
                                        <h3 className="text-lg font-black uppercase tracking-tighter text-[#1B3022] leading-none">{rel.nome}</h3>
                                    </div>
                                </Link>
                            ))}
                        </div>
                    </section>
                )}

                {profissionais.length > 0 && (
                    <section className="bg-[#1B3022] rounded-[2.5rem] shadow-xl p-8 space-y-4">
                        <h2 className="text-white font-black text-xl uppercase tracking-tighter">Guias que atendem aqui</h2>
                        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                            {profissionais.map((prof: any) => (
                                <div key={`${prof.tipoProf}-${prof.id}`} className="bg-white/10 rounded-3xl p-5 space-y-2">
                                    <p className="text-emerald-400 text-xs font-black uppercase tracking-widest">{prof.tipoProf}{prof.cadastur_verificado ? " · CADASTUR verificado" : ""}</p>
                                    <p className="text-white font-black">{prof.nome}</p>
                                    {prof.especialidades && <p className="text-emerald-50/70 text-xs">{prof.especialidades}</p>}
                                    {prof.whatsapp && <a href={`https://wa.me/55${String(prof.whatsapp).replace(/\D/g, "")}`} target="_blank" className="inline-block bg-emerald-500 text-white font-black uppercase text-xs px-4 py-2 rounded-xl">WhatsApp</a>}
                                </div>
                            ))}
                        </div>
                    </section>
                )}

                {(perto.comer.length > 0 || perto.dormir.length > 0) && (
                    <section className="grid grid-cols-1 md:grid-cols-2 gap-6">
                        {perto.comer.length > 0 && (
                            <div className="bg-white rounded-[2.5rem] shadow-xl border border-emerald-50 p-8 space-y-4">
                                <h2 className="flex items-center gap-2 text-[#1B3022] font-black text-xl uppercase tracking-tighter">
                                    <UtensilsCrossed className="text-emerald-600" /> {perto.comer[0].distancia <= 3 ? "Onde comer perto" : "Onde comer na região"}
                                </h2>
                                {perto.comer.map((item: any) => (
                                    <Link key={item.id} href={`/${item.slug}`} className="block border-b border-emerald-50 pb-3 last:border-0">
                                        <p className="font-black text-[#1B3022]">{item.nome}</p>
                                        <p className="text-gray-500 text-xs">{item.bairro} · a {item.distancia < 1 ? `${Math.round(item.distancia * 1000)} m` : `${item.distancia.toFixed(1).replace(".", ",")} km`}{item.horario_funcionamento ? ` · ${item.horario_funcionamento}` : ""}</p>
                                    </Link>
                                ))}
                            </div>
                        )}
                        {perto.dormir.length > 0 && (
                            <div className="bg-white rounded-[2.5rem] shadow-xl border border-emerald-50 p-8 space-y-4">
                                <h2 className="flex items-center gap-2 text-[#1B3022] font-black text-xl uppercase tracking-tighter">
                                    <BedDouble className="text-emerald-600" /> {perto.dormir[0].distancia <= 3 ? "Onde dormir perto" : "Onde dormir na região"}
                                </h2>
                                {perto.dormir.map((item: any) => (
                                    <Link key={item.id} href={`/${item.slug}`} className="block border-b border-emerald-50 pb-3 last:border-0">
                                        <p className="font-black text-[#1B3022]">{item.nome}</p>
                                        <p className="text-gray-500 text-xs">{item.bairro} · a {item.distancia < 1 ? `${Math.round(item.distancia * 1000)} m` : `${item.distancia.toFixed(1).replace(".", ",")} km`}{item.horario_funcionamento ? ` · ${item.horario_funcionamento}` : ""}</p>
                                    </Link>
                                ))}
                            </div>
                        )}
                    </section>
                )}
            </div>
        <CompartilharReportar titulo={ponto.nome} />
        <GaleriaLightbox
                fotos={[{ arquivo: ponto.foto }, ...(ponto.album || [])].filter((f: any) => f.arquivo || f).map((f: any) => f.arquivo || f)}
                indice={fotoAberta}
                titulo={ponto.nome}
                onFechar={() => setFotoAberta(null)}
                onMudar={setFotoAberta}
            />
        </main>
    );
}
