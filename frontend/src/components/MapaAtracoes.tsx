"use client";

import { useEffect, useRef } from "react";

export default function MapaAtracoes({ pontos, selecionado }: { pontos: any[]; selecionado: any }) {
    const ref = useRef<HTMLDivElement>(null);
    const mapaRef = useRef<any>(null);
    const marcadoresRef = useRef<Record<string, any>>({});

    useEffect(() => {
        let cancelado = false;
        async function iniciar() {
            if (!(window as any).L) {
                await new Promise<void>((resolve) => {
                    const css = document.createElement("link");
                    css.rel = "stylesheet";
                    css.href = "https://unpkg.com/leaflet@1.9.4/dist/leaflet.css";
                    document.head.appendChild(css);
                    const script = document.createElement("script");
                    script.src = "https://unpkg.com/leaflet@1.9.4/dist/leaflet.js";
                    script.onload = () => resolve();
                    document.body.appendChild(script);
                });
            }
            if (cancelado || !ref.current) return;
            const L = (window as any).L;
            if (!mapaRef.current) {
                delete L.Icon.Default.prototype._getIconUrl;
                L.Icon.Default.mergeOptions({
                    iconRetinaUrl: "https://unpkg.com/leaflet@1.9.4/dist/images/marker-icon-2x.png",
                    iconUrl: "https://unpkg.com/leaflet@1.9.4/dist/images/marker-icon.png",
                    shadowUrl: "https://unpkg.com/leaflet@1.9.4/dist/images/marker-shadow.png",
                });
                const mapa = L.map(ref.current, { scrollWheelZoom: false }).setView([-22.52, -42.99], 12);
                L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
                    attribution: "© OpenStreetMap",
                }).addTo(mapa);
                mapaRef.current = mapa;
            }
            const mapa = mapaRef.current;
            Object.values(marcadoresRef.current).forEach((m: any) => m.remove());
            marcadoresRef.current = {};
            const limites: any[] = [];
            pontos.forEach((p) => {
                if (!p.latitude || !p.longitude) return;
                const marcador = L.marker([p.latitude, p.longitude]).addTo(mapa);
                marcador.bindPopup(`<strong>${p.nome}</strong><br/>${p.bairro || ""}<br/><a href="/turismo/${p.slug}">Ver a atração</a>`);
                marcadoresRef.current[p.slug] = marcador;
                limites.push([p.latitude, p.longitude]);
            });
            try {
                const resp = await fetch("https://servicodados.ibge.gov.br/api/v3/malhas/municipios/3301850?formato=application/vnd.geo+json&qualidade=minima");
                const geo = await resp.json();
                const limite = L.geoJSON(geo, { style: { color: "#059669", weight: 3, fillOpacity: 0.05 } }).addTo(mapa);
                if (!selecionado) mapa.fitBounds(limite.getBounds(), { padding: [20, 20] });
            } catch {
                if (limites.length && !selecionado) mapa.fitBounds(limites, { padding: [30, 30] });
            }
        }
        iniciar();
        return () => { cancelado = true; };
    }, [pontos]);

    useEffect(() => {
        if (selecionado && mapaRef.current && selecionado.latitude) {
            mapaRef.current.setView([selecionado.latitude, selecionado.longitude], 15);
            marcadoresRef.current[selecionado.slug]?.openPopup();
        }
    }, [selecionado]);

    return <div ref={ref} className="w-full h-[500px] rounded-[3rem] z-0" />;
}
