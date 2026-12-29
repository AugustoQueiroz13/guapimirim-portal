import { ImageResponse } from "next/og";

export const runtime = "edge";

export async function GET(request: Request) {
    const { searchParams } = new URL(request.url);
    const foto = searchParams.get("foto");
    const titulo = searchParams.get("titulo") || "Guia Guapimirim";
    return new ImageResponse(
        (
            <div style={{ width: "100%", height: "100%", display: "flex", position: "relative", backgroundColor: "#1B3022" }}>
                {foto && <img src={foto} style={{ width: "100%", height: "100%", objectFit: "cover", position: "absolute" }} />}
                <div style={{ position: "absolute", bottom: 0, width: "100%", display: "flex", padding: "28px 40px", backgroundColor: "rgba(27,48,34,0.88)", color: "white", fontSize: 44, fontWeight: 800 }}>
                    {titulo}
                </div>
            </div>
        ),
        { width: 1200, height: 630 }
    );
}
