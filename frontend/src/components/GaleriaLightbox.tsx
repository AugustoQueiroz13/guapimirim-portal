"use client";

import { useEffect, useRef } from "react";
import { ChevronLeft, ChevronRight, X } from "lucide-react";

export default function GaleriaLightbox({
    fotos,
    indice,
    titulo,
    onFechar,
    onMudar,
}: {
    fotos: string[];
    indice: number | null;
    titulo: string;
    onFechar: () => void;
    onMudar: (indice: number) => void;
}) {
    const toqueX = useRef<number | null>(null);

    useEffect(() => {
        if (indice === null) return;
        const aoTeclar = (e: KeyboardEvent) => {
            if (e.key === "Escape") onFechar();
            if (e.key === "ArrowRight") onMudar((indice + 1) % fotos.length);
            if (e.key === "ArrowLeft") onMudar((indice - 1 + fotos.length) % fotos.length);
        };
        window.addEventListener("keydown", aoTeclar);
        return () => window.removeEventListener("keydown", aoTeclar);
    }, [indice, fotos.length, onFechar, onMudar]);

    if (indice === null || fotos.length === 0) return null;

    const proxima = () => onMudar((indice + 1) % fotos.length);
    const anterior = () => onMudar((indice - 1 + fotos.length) % fotos.length);

    return (
        <div
            className="fixed inset-0 z-50 bg-black/90 flex items-center justify-center p-4 select-none"
            onClick={onFechar}
            onTouchStart={(e) => { toqueX.current = e.touches[0].clientX; }}
            onTouchEnd={(e) => {
                if (toqueX.current === null) return;
                const delta = e.changedTouches[0].clientX - toqueX.current;
                toqueX.current = null;
                if (Math.abs(delta) < 40) return;
                if (delta < 0) proxima(); else anterior();
            }}
        >
            <img
                src={fotos[indice]}
                alt={titulo}
                className="max-h-[90vh] max-w-full rounded-2xl pointer-events-none"
                draggable={false}
            />
            <button
                aria-label="Fechar"
                onClick={(e) => { e.stopPropagation(); onFechar(); }}
                className="absolute top-4 right-4 bg-white/10 hover:bg-white/25 text-white rounded-full p-2 transition-colors"
            >
                <X className="w-6 h-6" />
            </button>
            {fotos.length > 1 && (
                <>
                    <button
                        aria-label="Foto anterior"
                        onClick={(e) => { e.stopPropagation(); anterior(); }}
                        className="absolute left-3 top-1/2 -translate-y-1/2 bg-white/10 hover:bg-white/25 text-white rounded-full p-2 transition-colors"
                    >
                        <ChevronLeft className="w-7 h-7" />
                    </button>
                    <button
                        aria-label="Próxima foto"
                        onClick={(e) => { e.stopPropagation(); proxima(); }}
                        className="absolute right-3 top-1/2 -translate-y-1/2 bg-white/10 hover:bg-white/25 text-white rounded-full p-2 transition-colors"
                    >
                        <ChevronRight className="w-7 h-7" />
                    </button>
                    <span className="absolute bottom-5 left-1/2 -translate-x-1/2 bg-black/60 text-white text-xs font-black px-3 py-1 rounded-full">
                        {indice + 1} de {fotos.length}
                    </span>
                </>
            )}
        </div>
    );
}
