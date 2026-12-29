"use client";

import { useState, useEffect } from "react";
import Header from "../../components/Header";
import {
    Bed, MapPin, Phone, MessageCircle, ArrowLeft,
    ExternalLink, LayoutGrid, Building, Home, Tent, Star
} from "lucide-react";
import Link from "next/link";
import { motion, AnimatePresence } from "framer-motion";

interface Hospedagem {
    id: number;
    slug: string;
    nome: string;
    tipo: string;
    descricao: string;
    bairro: string;
    endereco: string;
    telefone: string;
    foto: string | null;
    site_reserva: string;
    cafe_da_manha: boolean;
    pet_friendly: boolean;
    destaque: boolean;
}

export default function HospedagemPage() {
    const [pousadas, setPousadas] = useState<Hospedagem[]>([]);
    const [loading, setLoading] = useState(true);
    const [filtro, setFiltro] = useState("TODOS");
    const [busca, setBusca] = useState("");

    function shuffleArray(array: Hospedagem[]) {
        for (let i = array.length - 1; i > 0; i--) {
            const j = Math.floor(Math.random() * (i + 1));
            [array[i], array[j]] = [array[j], array[i]];
        }
        return array;
    }

    useEffect(() => {
        async function fetchHospedagens() {
            try {
                const apiUrl = (process.env.NEXT_PUBLIC_API_URL || "http://127.0.0.1:8000").replace(/\/$/, "");
                const response = await fetch(`${apiUrl}/api/hospedagem/`);
                if (!response.ok) throw new Error('Erro ao buscar dados');
                const data = await response.json();
                const dadosEmbaralhados = shuffleArray(data);
                setPousadas(dadosEmbaralhados);
            } catch (error) {
                console.error("Erro na conexão com API:", error);
            } finally {
                setLoading(false);
            }
        }
        fetchHospedagens();
    }, []);

    const pousadasFiltradasBase = filtro === "TODOS"
        ? pousadas
        : pousadas.filter((p) => p.tipo === filtro);

    const normalizar = (t: string) => (t || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
    const pousadasFiltradas = pousadasFiltradasBase.filter((item: any) => !busca || normalizar([item.nome, item.bairro, item.descricao, item.introducao, item.especialidade].filter(Boolean).join(" ")).includes(normalizar(busca)));


    const getWhatsappLink = (phone: string) => {
        const cleanNumber = phone.replace(/\D/g, '');
        return `https://wa.me/55${cleanNumber}`;
    };

    return (
        <div className="flex flex-col min-h-screen bg-[#F8FAF9]">
            <Header />

            <main className="flex-grow font-sans antialiased text-[#2D3A30]">
                <header className="relative bg-[#1B3022] pt-48 pb-40 rounded-b-[4rem] shadow-2xl overflow-hidden text-center">
                    <div className="absolute inset-0 z-0">
                        <img
                            src="/hospedagem.jpg"
                            className="w-full h-full object-cover opacity-40 mix-blend-overlay"
                            alt="Hospedagem em Guapimirim"
                        />
                        <div className="absolute inset-0 bg-gradient-to-t from-[#1B3022] via-transparent to-[#1B3022]/60"></div>
                    </div>
                    <div className="relative z-10 max-w-4xl mx-auto px-6">
                        <Link href="/" className="inline-flex items-center gap-2 text-emerald-400 font-black text-[10px] uppercase tracking-[0.2em] mb-8 hover:text-white transition-colors">
                            <ArrowLeft className="w-4 h-4" /> Voltar ao Início
                        </Link>
                        <h1 className="text-white text-5xl md:text-8xl font-black uppercase tracking-tighter mb-4">Hospedagem</h1>
                        <p className="text-emerald-400 font-bold uppercase tracking-[0.3em] text-xs italic">Onde descansar na Terra do Dedo de Deus</p>
                    </div>
                </header>

                <div className="max-w-7xl mx-auto px-6 relative z-20">
                    <div className="max-w-xl mx-auto -mt-8 mb-6 relative z-20">
                        <input value={busca} onChange={(e) => setBusca(e.target.value)} placeholder="Buscar pousada, bairro..." className="w-full px-6 py-4 rounded-2xl bg-white shadow-xl border border-emerald-100 text-sm font-medium outline-none focus:ring-2 focus:ring-emerald-400" />
                    </div>
                    <nav className="flex justify-start gap-3 overflow-x-auto pb-6 scrollbar-hide">
                        {[
                            { id: "TODOS", label: "Tudo", icon: LayoutGrid },
                            { id: "POUSADA", label: "Pousadas", icon: Bed },
                            { id: "HOTEL", label: "Hotéis", icon: Building },
                            { id: "CHALE", label: "Chalés", icon: Home },
                            { id: "CAMPING", label: "Camping", icon: Tent },
                        ].map((item) => (
                            <button
                                key={item.id}
                                onClick={() => setFiltro(item.id)}
                                className={`flex items-center gap-2 px-7 py-4 rounded-2xl text-xs font-black transition-all duration-300 whitespace-nowrap shadow-xl flex-shrink-0 ${filtro === item.id
                                    ? "bg-emerald-500 text-white scale-105 shadow-emerald-500/20"
                                    : "bg-white text-[#1B3022] border border-emerald-100 hover:bg-emerald-50"
                                    }`}
                            >
                                <item.icon className={`w-4 h-4 ${filtro === item.id ? "text-white" : "text-emerald-500"}`} />
                                {item.label}
                            </button>
                        ))}
                    </nav>

                    <div className="pt-12 pb-20">
                        {loading ? (
                            <div className="text-center py-20">
                                <p className="text-emerald-600 font-black uppercase tracking-widest animate-pulse">Carregando Hospedagens...</p>
                            </div>
                        ) : (
                            <>
                                {pousadasFiltradas.length === 0 ? (
                                    <div className="text-center py-20 opacity-50">
                                        <p className="font-black uppercase tracking-widest">Nenhuma hospedagem encontrada.</p>
                                    </div>
                                ) : (
                                    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
                                        <AnimatePresence mode="popLayout">
                                            {pousadasFiltradas.map((pousada) => {

                                                const cardContent = (
                                                    <>
                                                        <div className="h-48 bg-emerald-100 relative overflow-hidden flex-shrink-0">
                                                            {pousada.destaque && (
                                                                <div className="absolute top-4 left-4 z-20 bg-yellow-400 text-yellow-900 px-3 py-1.5 rounded-full text-[9px] font-black uppercase tracking-widest shadow-md flex items-center gap-1.5">
                                                                    <Star size={12} className="fill-yellow-900" /> Destaque da Cidade
                                                                </div>
                                                            )}

                                                            {pousada.foto ? (
                                                                <img src={pousada.foto} className="w-full h-full object-cover transition-transform duration-700 group-hover:scale-110" alt={pousada.nome} />
                                                            ) : (
                                                                <div className="w-full h-full flex flex-col items-center justify-center text-emerald-800/20">
                                                                    <Bed size={48} />
                                                                    <span className="text-[10px] font-black uppercase mt-2">Sem foto</span>
                                                                </div>
                                                            )}
                                                            <div className={`absolute top-4 right-4 bg-white/90 backdrop-blur px-3 py-1 rounded-full text-[9px] font-black uppercase ${pousada.destaque ? 'text-yellow-700' : 'text-emerald-700'} shadow-sm z-10`}>
                                                                {pousada.bairro}
                                                            </div>

                                                            <div className="absolute bottom-4 left-4 flex gap-2 z-10">
                                                                {pousada.pet_friendly && (
                                                                    <span className="bg-[#1B3022]/90 backdrop-blur px-2 py-1 rounded-lg text-[8px] font-bold uppercase text-emerald-400 shadow-sm">Pet Friendly</span>
                                                                )}
                                                                {pousada.cafe_da_manha && (
                                                                    <span className="bg-emerald-500/90 backdrop-blur px-2 py-1 rounded-lg text-[8px] font-bold uppercase text-white shadow-sm">Café Incluso</span>
                                                                )}
                                                            </div>
                                                        </div>

                                                        <div className="p-8 space-y-4 flex flex-col flex-grow">
                                                            <div>
                                                                <p className={`text-[9px] font-black ${pousada.destaque ? 'text-yellow-600' : 'text-emerald-600'} uppercase tracking-widest mb-1`}>{pousada.tipo}</p>
                                                                <h3 className="text-xl font-black uppercase tracking-tighter text-[#1B3022] leading-none mb-2">{pousada.nome}</h3>
                                                                <p className="text-gray-500 text-xs font-medium leading-relaxed italic line-clamp-3">
                                                                    {pousada.descricao}
                                                                </p>
                                                            </div>

                                                            <div className="pt-4 border-t border-emerald-50 mt-auto space-y-3">
                                                                <div className="flex items-start gap-2 text-black">
                                                                    <MapPin size={14} className="mt-0.5 text-emerald-600" />
                                                                    <p className="text-sm font-bold leading-tight">{pousada.endereco}</p>
                                                                </div>

                                                                <div className="flex flex-wrap gap-3 pt-2">
                                                                    <button
                                                                        onClick={(e) => {
                                                                            e.preventDefault();
                                                                            e.stopPropagation();
                                                                            window.location.href = `tel:${pousada.telefone}`;
                                                                        }}
                                                                        className="flex items-center gap-1.5 text-[#1B3022] font-black text-[9px] uppercase hover:text-emerald-600 transition-colors bg-emerald-50 px-3 py-2 rounded-xl flex-1 justify-center"
                                                                    >
                                                                        <Phone size={12} className="text-emerald-500" /> Ligar
                                                                    </button>

                                                                    <button
                                                                        onClick={(e) => {
                                                                            e.preventDefault();
                                                                            e.stopPropagation();
                                                                            window.open(getWhatsappLink(pousada.telefone), '_blank');
                                                                        }}
                                                                        className="flex items-center gap-1.5 text-white font-black text-[9px] uppercase hover:bg-emerald-600 transition-colors bg-emerald-500 px-3 py-2 rounded-xl flex-1 justify-center shadow-md"
                                                                    >
                                                                        <MessageCircle size={12} /> WhatsApp
                                                                    </button>

                                                                    {pousada.site_reserva && (
                                                                        <button
                                                                            onClick={(e) => {
                                                                                e.preventDefault();
                                                                                e.stopPropagation();
                                                                                window.open(pousada.site_reserva, '_blank');
                                                                            }}
                                                                            className="flex items-center gap-1.5 text-[#1B3022] font-black text-[9px] uppercase hover:bg-gray-100 transition-colors border border-gray-200 px-3 py-2 rounded-xl"
                                                                        >
                                                                            Site <ExternalLink size={10} />
                                                                        </button>
                                                                    )}
                                                                </div>
                                                            </div>
                                                        </div>
                                                    </>
                                                );

                                                return (
                                                    <motion.div
                                                        key={pousada.id}
                                                        layout
                                                        initial={{ opacity: 0, y: 20 }}
                                                        animate={{ opacity: 1, y: 0 }}
                                                        exit={{ opacity: 0, scale: 0.95 }}
                                                        className={`bg-white rounded-[3rem] overflow-hidden shadow-xl border ${pousada.destaque ? 'border-yellow-400 shadow-yellow-500/20 ring-2 ring-yellow-400/50' : 'border-emerald-50'} group hover:-translate-y-2 transition-all duration-300 flex flex-col h-full`}
                                                    >
                                                        {pousada.destaque ? (
                                                            <Link href={`/${pousada.slug}`} className="flex flex-col flex-grow">
                                                                {cardContent}
                                                            </Link>
                                                        ) : (
                                                            <div className="flex flex-col flex-grow">
                                                                {cardContent}
                                                            </div>
                                                        )}
                                                    </motion.div>
                                                );
                                            })}
                                        </AnimatePresence>
                                    </div>
                                )}
                            </>
                        )}
                    </div>
                </div>
            </main>
        </div>
    );
}