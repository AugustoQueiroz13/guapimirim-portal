"use client";

import { useState } from "react";
import { Share2, Flag, Check, X } from "lucide-react";

export default function CompartilharReportar({ titulo }: { titulo: string }) {
    const [copiado, setCopiado] = useState(false);
    const [aberto, setAberto] = useState(false);
    const [tipo, setTipo] = useState("INFORMACAO_ERRADA");
    const [descricao, setDescricao] = useState("");
    const [contato, setContato] = useState("");
    const [enviando, setEnviando] = useState(false);
    const [enviado, setEnviado] = useState(false);
    const [erro, setErro] = useState(false);

    async function compartilhar() {
        const url = window.location.href;
        if (navigator.share) {
            try { await navigator.share({ title: `${titulo} | Guia Guapimirim`, url }); } catch {}
        } else {
            await navigator.clipboard.writeText(url);
            setCopiado(true);
            setTimeout(() => setCopiado(false), 2500);
        }
    }

    async function enviar(e: React.FormEvent) {
        e.preventDefault();
        setEnviando(true); setErro(false);
        const api = (process.env.NEXT_PUBLIC_API_URL || "https://guapimirim-portal.onrender.com").replace(/\/$/, "");
        try {
            const r = await fetch(`${api}/api/relatos/`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ pagina_nome: titulo, pagina_url: window.location.href, tipo, descricao, contato }),
            });
            if (!r.ok) throw new Error();
            setEnviado(true);
        } catch { setErro(true); }
        setEnviando(false);
    }

    return (
        <div className="max-w-6xl mx-auto px-6 pb-16">
            <div className="flex flex-wrap items-center gap-4 border-t border-emerald-100 pt-8">
                <button onClick={compartilhar} className="inline-flex items-center gap-2 bg-[#1B3022] text-white px-6 py-3 rounded-2xl text-xs font-black uppercase tracking-widest hover:bg-emerald-700 transition-colors">
                    {copiado ? <Check size={14} /> : <Share2 size={14} />} {copiado ? "Link copiado" : "Compartilhar"}
                </button>
                <button onClick={() => setAberto(!aberto)} className="inline-flex items-center gap-1 text-xs text-gray-400 underline underline-offset-4 hover:text-gray-600">
                    <Flag size={12} /> Reportar um problema nesta página
                </button>
            </div>
            {aberto && !enviado && (
                <form onSubmit={enviar} className="mt-6 bg-white rounded-3xl border border-emerald-100 shadow-sm p-6 space-y-4 max-w-xl">
                    <div className="flex items-center justify-between">
                        <h3 className="font-black text-[#1B3022]">Reportar um problema</h3>
                        <button type="button" onClick={() => setAberto(false)} aria-label="Fechar"><X size={18} /></button>
                    </div>
                    <p className="text-sm text-gray-500">Viu alguma informação errada ou desatualizada em <strong>{titulo}</strong>? Conta pra gente que corrigimos.</p>
                    <select value={tipo} onChange={(e) => setTipo(e.target.value)} className="w-full border border-gray-200 rounded-xl px-4 py-3 text-sm">
                        <option value="INFORMACAO_ERRADA">Informação errada</option>
                        <option value="HORARIO">Horário desatualizado</option>
                        <option value="FOTO">Foto errada ou inadequada</option>
                        <option value="FECHADO">Local fechado</option>
                        <option value="OUTRO">Outro</option>
                    </select>
                    <textarea required value={descricao} onChange={(e) => setDescricao(e.target.value)} rows={4} placeholder="Descreva o problema..." className="w-full border border-gray-200 rounded-xl px-4 py-3 text-sm" />
                    <input value={contato} onChange={(e) => setContato(e.target.value)} placeholder="Seu e-mail ou telefone (opcional)" className="w-full border border-gray-200 rounded-xl px-4 py-3 text-sm" />
                    {erro && <p className="text-sm text-red-600">Não conseguimos enviar agora. Tente de novo em instantes.</p>}
                    <button disabled={enviando} className="bg-emerald-600 text-white px-6 py-3 rounded-2xl text-xs font-black uppercase tracking-widest hover:bg-emerald-700 disabled:opacity-50">
                        {enviando ? "Enviando..." : "Enviar relato"}
                    </button>
                </form>
            )}
            {enviado && <p className="mt-6 text-sm font-bold text-emerald-700">Obrigado! Recebemos seu relato e vamos conferir a página.</p>}
        </div>
    );
}
