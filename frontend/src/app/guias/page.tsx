import Header from "../../components/Header";

type Profissional = {
    id: number; nome: string; descricao: string; foto: string | null;
    whatsapp: string; instagram: string | null; cadastur_verificado: boolean;
    especialidades: string; atracoes: string[];
};

async function buscar(caminho: string): Promise<Profissional[]> {
    const api = (process.env.NEXT_PUBLIC_API_URL || "https://guapimirim-portal.onrender.com").replace(/\/$/, "");
    try {
        const res = await fetch(`${api}${caminho}`, { next: { revalidate: 300 } });
        if (!res.ok) return [];
        return await res.json();
    } catch { return []; }
}

function Cartao({ p, tipo }: { p: Profissional; tipo: string }) {
    const zap = (p.whatsapp || "").replace(/\D/g, "");
    return (
        <article className="bg-white rounded-[2rem] shadow-xl border border-emerald-50 p-8 space-y-4">
            {p.foto && <img src={p.foto} alt={p.nome} className="w-full h-48 object-cover rounded-3xl" />}
            <span className="text-emerald-600 font-black text-xs uppercase tracking-widest">{tipo}</span>
            <h2 className="text-2xl font-black uppercase tracking-tighter text-[#1B3022]">{p.nome}</h2>
            {p.cadastur_verificado && <span className="inline-block bg-emerald-100 text-emerald-700 text-xs font-black uppercase px-3 py-1 rounded-full">CADASTUR verificado</span>}
            {p.especialidades && <p className="text-sm font-bold text-gray-500">{p.especialidades}</p>}
            {p.descricao && <p className="text-sm text-gray-600 leading-relaxed">{p.descricao}</p>}
            {zap && <a href={`https://wa.me/55${zap}`} target="_blank" className="inline-block bg-emerald-500 hover:bg-emerald-600 text-white font-black uppercase text-xs tracking-widest px-6 py-3 rounded-2xl">Chamar no WhatsApp</a>}
        </article>
    );
}

export default async function GuiasPage() {
    const [guias, agencias] = await Promise.all([buscar("/api/guias/"), buscar("/api/agencias/")]);
    return (
        <div className="flex flex-col min-h-screen bg-[#F8FAF9]">
            <Header />
            <main className="flex-grow max-w-7xl mx-auto px-6 pt-40 pb-24 w-full">
                <h1 className="text-5xl font-black uppercase tracking-tighter text-[#1B3022] mb-4">Guias e Agências</h1>
                <p className="text-gray-500 font-medium mb-12 max-w-2xl">Profissionais que atendem as cachoeiras, trilhas e picos de Guapimirim, terra do Dedo de Deus.</p>
                {guias.length === 0 && agencias.length === 0 ? (
                    <div className="bg-white rounded-[2rem] shadow-xl p-12 text-center space-y-4">
                        <p className="font-bold text-gray-500">Os primeiros guias e agências estão chegando.</p>
                        <a href="/anuncie" className="inline-block bg-emerald-500 text-white font-black uppercase text-xs tracking-widest px-8 py-4 rounded-2xl">Sou guia ou agência, quero anunciar</a>
                    </div>
                ) : (
                    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
                        {guias.map(g => <Cartao key={`g${g.id}`} p={g} tipo="Guia de Turismo" />)}
                        {agencias.map(a => <Cartao key={`a${a.id}`} p={a} tipo="Agência de Turismo" />)}
                    </div>
                )}
            </main>
        </div>
    );
}
