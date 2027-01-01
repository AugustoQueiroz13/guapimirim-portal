import { GoogleAnalytics } from '@next/third-parties/google'
import Header from '../components/Header'
import Footer from '../components/Footer'
import InstalarApp from '../components/InstalarApp'
import type { Metadata } from "next";
import { Inter } from "next/font/google";
import "./globals.css";

const inter = Inter({ subsets: ["latin"] });

export const metadata: Metadata = {
  metadataBase: new URL("https://guiaguapimirim.com.br"),
  title: {
    default: "Guia Guapimirim | Terra do Dedo de Deus: cachoeiras, trilhas, onde comer e onde dormir",
    template: "%s | Guia Guapimirim",
  },
  description: "O guia completo de Guapimirim, RJ, terra do Dedo de Deus: cachoeiras, poços, trilhas, picos da Serra dos Órgãos, restaurantes, pousadas, comércio, horários de ônibus e dicas práticas para visitar a cidade.",
  keywords: ["Guapimirim", "Guia Guapimirim", "Dedo de Deus", "Serra dos Órgãos", "Parnaso", "cachoeiras Guapimirim", "Poço Verde", "trilhas Guapimirim", "pousadas Guapimirim", "restaurantes Guapimirim", "turismo Guapimirim", "Vale da Lua Guapimirim", "APA Guapi-Mirim"],
  authors: [{ name: "Guia Guapimirim" }],
  alternates: {
    canonical: "https://guiaguapimirim.com.br",
  },
  manifest: "/manifest.webmanifest",
  icons: {
    icon: "/icon.svg",
    apple: "/apple-touch-icon.png",
  },
  appleWebApp: {
    capable: true,
    statusBarStyle: "default",
    title: "Guia Guapi",
  },
  openGraph: {
    type: "website",
    locale: "pt_BR",
    url: "https://guiaguapimirim.com.br",
    siteName: "Guia Guapimirim",
    title: "Guia Guapimirim | Terra do Dedo de Deus",
    description: "Cachoeiras, trilhas, picos, onde comer e onde dormir em Guapimirim, RJ. O guia completo da cidade, com mapa, regras de acesso e dicas práticas.",
    images: [
      {
        url: "https://crwlzckknosrueyjsvbv.supabase.co/storage/v1/object/public/media/turismo/og-guia-guapimirim.jpg",
        width: 1200,
        height: 630,
        alt: "Guia Guapimirim, terra do Dedo de Deus, Serra dos Órgãos",
      },
    ],
  },
  twitter: {
    card: "summary_large_image",
    title: "Guia Guapimirim | Terra do Dedo de Deus",
    description: "Cachoeiras, trilhas, picos, onde comer e onde dormir em Guapimirim, RJ.",
    images: ["https://crwlzckknosrueyjsvbv.supabase.co/storage/v1/object/public/media/turismo/og-guia-guapimirim.jpg"],
  },
  robots: {
    index: true,
    follow: true,
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="pt-br">
      <body className={inter.className}>
        <Header />
        {children}
        <Footer />
        <InstalarApp />
      </body>
      {/* Insira aqui o seu ID de Medição */}
      <GoogleAnalytics gaId="G-XXXXXXXXXX" />
    </html>
  )
}