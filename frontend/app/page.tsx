"use client"

import Link from "next/link"
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Leaf, Shield, Zap, MessageSquare, Map, BarChart3, ArrowRight, Sparkles, Cpu, Satellite, Globe, Trees, Droplets, Flame, Wind } from "lucide-react"

export default function Home() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-green-50 via-emerald-50 to-teal-50 dark:from-gray-900 dark:via-gray-800 dark:to-gray-900 bg-forest-pattern">
      {/* Header */}
      <header className="border-b bg-white/80 dark:bg-gray-900/80 backdrop-blur-md sticky top-0 z-50 shadow-sm">
        <div className="container mx-auto px-4 py-4 flex items-center justify-between">
          <div className="flex items-center gap-3 animate-slide-in-left">
            <div className="relative">
              <Leaf className="h-10 w-10 text-green-600 animate-pulse-glow" />
              <Sparkles className="h-4 w-4 text-yellow-500 absolute -top-1 -right-1 animate-bounce" />
            </div>
            <div>
              <h1 className="text-2xl font-bold text-gray-900 dark:text-white">
                Forest Monitor
              </h1>
              <p className="text-xs text-green-600 dark:text-green-400">Intelligent Ecosystem Protection</p>
            </div>
          </div>
          <nav className="flex gap-2 animate-slide-in-right">
            <Link href="/about">
              <Button variant="ghost" className="font-medium">À propos</Button>
            </Link>
            <Link href="/contact">
              <Button variant="ghost" className="font-medium">Contact</Button>
            </Link>
            <Link href="/login">
              <Button variant="ghost" className="font-medium">Connexion</Button>
            </Link>
            <Link href="/register">
              <Button className="bg-gradient-to-r from-green-600 to-emerald-600 hover:from-green-700 hover:to-emerald-700 shadow-lg animate-pulse-glow">
                S'inscrire
              </Button>
            </Link>
          </nav>
        </div>
      </header>

      {/* Hero Section */}
      <section className="container mx-auto px-4 py-24 text-center relative overflow-hidden">
        {/* Background Decorations */}
        <div className="absolute top-20 left-10 opacity-10 animate-float">
          <Trees className="h-32 w-32 text-green-600" />
        </div>
        <div className="absolute top-40 right-20 opacity-10 animate-float" style={{ animationDelay: '2s' }}>
          <Globe className="h-24 w-24 text-emerald-600" />
        </div>
        <div className="absolute bottom-20 left-1/4 opacity-10 animate-float" style={{ animationDelay: '4s' }}>
          <Satellite className="h-20 w-20 text-teal-600" />
        </div>

        <div className="relative z-10 animate-slide-up">
          <div className="inline-flex items-center gap-2 bg-green-100 dark:bg-green-900/30 px-4 py-2 rounded-full mb-6">
            <Sparkles className="h-4 w-4 text-green-600" />
            <span className="text-sm font-medium text-green-700 dark:text-green-300">
              AI-Powered Forest Protection
            </span>
          </div>

          <h2 className="text-6xl md:text-7xl font-bold text-gray-900 dark:text-white mb-6 leading-tight">
            Surveillance Forestière
            <br />
            <span className="text-gradient">Intelligente</span>
          </h2>

          <p className="text-xl md:text-2xl text-gray-600 dark:text-gray-300 mb-8 max-w-4xl mx-auto leading-relaxed">
            Plateforme IA de pointe pour la protection des écosystèmes forestiers.
            Prédiction des risques, surveillance IoT en temps réel, et prise de décision éclairée.
          </p>

          <div className="flex flex-col sm:flex-row gap-4 justify-center items-center">
            <Link href="/dashboard">
              <Button size="lg" className="bg-gradient-to-r from-green-600 to-emerald-600 hover:from-green-700 hover:to-emerald-700 text-lg px-10 py-6 shadow-xl hover:shadow-2xl transition-all card-hover">
                Accéder au Dashboard
                <ArrowRight className="ml-2 h-5 w-5" />
              </Button>
            </Link>
            <Link href="/about">
              <Button size="lg" variant="outline" className="text-lg px-10 py-6 border-2 hover:bg-white dark:hover:bg-gray-800 transition-all">
                En savoir plus
              </Button>
            </Link>
          </div>

          {/* Hero Image Placeholder */}
          <div className="mt-16 relative">
            <div className="bg-gradient-to-br from-green-200 via-emerald-200 to-teal-200 dark:from-green-900/30 dark:via-emerald-900/30 dark:to-teal-900/30 rounded-3xl p-8 shadow-2xl max-w-5xl mx-auto glass">
              <div className="aspect-video bg-gradient-to-br from-green-100 to-emerald-100 dark:from-green-800 dark:to-emerald-800 rounded-2xl flex items-center justify-center relative overflow-hidden">
                <div className="absolute inset-0 bg-leaf-pattern opacity-30"></div>
                <div className="relative z-10 text-center">
                  <div className="grid grid-cols-3 gap-4 max-w-2xl mx-auto">
                    <div className="bg-white/80 dark:bg-gray-800/80 p-4 rounded-xl shadow-lg animate-scale-in">
                      <Flame className="h-8 w-8 text-orange-500 mx-auto mb-2" />
                      <div className="text-2xl font-bold text-gray-900 dark:text-white">3</div>
                      <div className="text-xs text-gray-600 dark:text-gray-300">Alertes Actives</div>
                    </div>
                    <div className="bg-white/80 dark:bg-gray-800/80 p-4 rounded-xl shadow-lg animate-scale-in" style={{ animationDelay: '0.1s' }}>
                      <Cpu className="h-8 w-8 text-blue-500 mx-auto mb-2" />
                      <div className="text-2xl font-bold text-gray-900 dark:text-white">524</div>
                      <div className="text-xs text-gray-600 dark:text-gray-300">Capteurs</div>
                    </div>
                    <div className="bg-white/80 dark:bg-gray-800/80 p-4 rounded-xl shadow-lg animate-scale-in" style={{ animationDelay: '0.2s' }}>
                      <Droplets className="h-8 w-8 text-cyan-500 mx-auto mb-2" />
                      <div className="text-2xl font-bold text-gray-900 dark:text-white">65%</div>
                      <div className="text-xs text-gray-600 dark:text-gray-300">Humidité</div>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Features */}
      <section className="container mx-auto px-4 py-24">
        <div className="text-center mb-16 animate-slide-up">
          <h3 className="text-4xl md:text-5xl font-bold text-gray-900 dark:text-white mb-4">
            Fonctionnalités <span className="text-gradient">Puissantes</span>
          </h3>
          <p className="text-xl text-gray-600 dark:text-gray-300 max-w-2xl mx-auto">
            Une suite complète d'outils pour surveiller, analyser et protéger vos écosystèmes forestiers
          </p>
        </div>

        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-8">
          <Card className="border-2 border-green-100 dark:border-green-900 hover:border-green-500 dark:hover:border-green-500 transition-all card-hover bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm">
            <CardHeader>
              <div className="w-16 h-16 bg-gradient-to-br from-green-500 to-emerald-500 rounded-2xl flex items-center justify-center mb-4 shadow-lg">
                <Shield className="h-8 w-8 text-white" />
              </div>
              <CardTitle className="text-xl">Prédiction IA</CardTitle>
              <CardDescription className="text-base">
                Modèles ML avancés (Random Forest, XGBoost, LSTM) pour prédire incendies, sécheresses et déforestation avec 98% de précision
              </CardDescription>
            </CardHeader>
          </Card>

          <Card className="border-2 border-green-100 dark:border-green-900 hover:border-green-500 dark:hover:border-green-500 transition-all card-hover bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm">
            <CardHeader>
              <div className="w-16 h-16 bg-gradient-to-br from-blue-500 to-cyan-500 rounded-2xl flex items-center justify-center mb-4 shadow-lg">
                <Zap className="h-8 w-8 text-white" />
              </div>
              <CardTitle className="text-xl">Surveillance IoT</CardTitle>
              <CardDescription className="text-base">
                500+ capteurs en temps réel pour température, humidité, fumée, mouvement, sol et conditions météorologiques
              </CardDescription>
            </CardHeader>
          </Card>

          <Card className="border-2 border-green-100 dark:border-green-900 hover:border-green-500 dark:hover:border-green-500 transition-all card-hover bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm">
            <CardHeader>
              <div className="w-16 h-16 bg-gradient-to-br from-purple-500 to-pink-500 rounded-2xl flex items-center justify-center mb-4 shadow-lg">
                <Map className="h-8 w-8 text-white" />
              </div>
              <CardTitle className="text-xl">Cartographie Interactive</CardTitle>
              <CardDescription className="text-base">
                Visualisation spatiale avec PostGIS, heatmaps des risques, et suivi GPS des capteurs en temps réel
              </CardDescription>
            </CardHeader>
          </Card>

          <Card className="border-2 border-green-100 dark:border-green-900 hover:border-green-500 dark:hover:border-green-500 transition-all card-hover bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm">
            <CardHeader>
              <div className="w-16 h-16 bg-gradient-to-br from-yellow-500 to-orange-500 rounded-2xl flex items-center justify-center mb-4 shadow-lg">
                <MessageSquare className="h-8 w-8 text-white" />
              </div>
              <CardTitle className="text-xl">Chatbot Intelligent</CardTitle>
              <CardDescription className="text-base">
                Assistant IA multilingue (FR, EN, ES) avec LangChain pour questions environnementales et recommandations
              </CardDescription>
            </CardHeader>
          </Card>

          <Card className="border-2 border-green-100 dark:border-green-900 hover:border-green-500 dark:hover:border-green-500 transition-all card-hover bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm">
            <CardHeader>
              <div className="w-16 h-16 bg-gradient-to-br from-red-500 to-rose-500 rounded-2xl flex items-center justify-center mb-4 shadow-lg">
                <BarChart3 className="h-8 w-8 text-white" />
              </div>
              <CardTitle className="text-xl">Analytics Avancés</CardTitle>
              <CardDescription className="text-base">
                Tableaux de bord interactifs avec métriques en temps réel, tendances historiques et rapports personnalisés
              </CardDescription>
            </CardHeader>
          </Card>

          <Card className="border-2 border-green-100 dark:border-green-900 hover:border-green-500 dark:hover:border-green-500 transition-all card-hover bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm">
            <CardHeader>
              <div className="w-16 h-16 bg-gradient-to-br from-teal-500 to-green-500 rounded-2xl flex items-center justify-center mb-4 shadow-lg">
                <Wind className="h-8 w-8 text-white" />
              </div>
              <CardTitle className="text-xl">Alertes Précoces</CardTitle>
              <CardDescription className="text-base">
                Notifications automatiques multi-canal (email, SMS, push) avec scénarios d'intervention pré-configurés
              </CardDescription>
            </CardHeader>
          </Card>
        </div>
      </section>

      {/* Stats Section */}
      <section className="container mx-auto px-4 py-24">
        <div className="bg-gradient-to-br from-green-600 via-emerald-600 to-teal-600 rounded-3xl p-12 shadow-2xl relative overflow-hidden">
          <div className="absolute inset-0 bg-leaf-pattern opacity-10"></div>
          <div className="relative z-10">
            <h3 className="text-4xl font-bold text-white text-center mb-12">
              Nos Résultats en Chiffres
            </h3>
            <div className="grid md:grid-cols-4 gap-8 text-center">
              <div className="animate-scale-in">
                <div className="text-5xl font-bold text-white mb-2">500+</div>
                <div className="text-green-100 text-lg">Capteurs Déployés</div>
              </div>
              <div className="animate-scale-in" style={{ animationDelay: '0.1s' }}>
                <div className="text-5xl font-bold text-white mb-2">98%</div>
                <div className="text-green-100 text-lg">Précision Prédictions</div>
              </div>
              <div className="animate-scale-in" style={{ animationDelay: '0.2s' }}>
                <div className="text-5xl font-bold text-white mb-2">24/7</div>
                <div className="text-green-100 text-lg">Surveillance Continue</div>
              </div>
              <div className="animate-scale-in" style={{ animationDelay: '0.3s' }}>
                <div className="text-5xl font-bold text-white mb-2">&lt;2s</div>
                <div className="text-green-100 text-lg">Temps de Réponse</div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="container mx-auto px-4 py-24">
        <div className="text-center max-w-3xl mx-auto animate-slide-up">
          <h3 className="text-4xl md:text-5xl font-bold text-gray-900 dark:text-white mb-6">
            Prêt à Protéger Vos Forêts?
          </h3>
          <p className="text-xl text-gray-600 dark:text-gray-300 mb-8">
            Rejoignez les centaines d'organisations qui utilisent Forest Monitor pour sauver nos écosystèmes
          </p>
          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <Link href="/register">
              <Button size="lg" className="bg-gradient-to-r from-green-600 to-emerald-600 hover:from-green-700 hover:to-emerald-700 text-lg px-10 py-6 shadow-xl">
                Commencer Gratuitement
              </Button>
            </Link>
            <Link href="/contact">
              <Button size="lg" variant="outline" className="text-lg px-10 py-6 border-2">
                Demander une Démo
              </Button>
            </Link>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="border-t bg-white dark:bg-gray-900 mt-16">
        <div className="container mx-auto px-4 py-12">
          <div className="grid md:grid-cols-4 gap-8 mb-8">
            <div>
              <div className="flex items-center gap-2 mb-4">
                <Leaf className="h-8 w-8 text-green-600" />
                <h4 className="text-xl font-bold text-gray-900 dark:text-white">Forest Monitor</h4>
              </div>
              <p className="text-gray-600 dark:text-gray-400">
                Plateforme intelligente de surveillance forestière avec IA et IoT
              </p>
            </div>
            <div>
              <h5 className="font-semibold text-gray-900 dark:text-white mb-4">Produit</h5>
              <ul className="space-y-2 text-gray-600 dark:text-gray-400">
                <li><Link href="/about" className="hover:text-green-600">À propos</Link></li>
                <li><Link href="/features" className="hover:text-green-600">Fonctionnalités</Link></li>
                <li><Link href="/pricing" className="hover:text-green-600">Tarifs</Link></li>
              </ul>
            </div>
            <div>
              <h5 className="font-semibold text-gray-900 dark:text-white mb-4">Ressources</h5>
              <ul className="space-y-2 text-gray-600 dark:text-gray-400">
                <li><Link href="/docs" className="hover:text-green-600">Documentation</Link></li>
                <li><Link href="/api" className="hover:text-green-600">API</Link></li>
                <li><Link href="/blog" className="hover:text-green-600">Blog</Link></li>
              </ul>
            </div>
            <div>
              <h5 className="font-semibold text-gray-900 dark:text-white mb-4">Contact</h5>
              <ul className="space-y-2 text-gray-600 dark:text-gray-400">
                <li><Link href="/contact" className="hover:text-green-600">Nous contacter</Link></li>
                <li><Link href="/support" className="hover:text-green-600">Support</Link></li>
                <li>contact@forest-monitor.com</li>
              </ul>
            </div>
          </div>
          <div className="border-t pt-8 text-center text-gray-600 dark:text-gray-400">
            <p>© 2024 Forest Ecosystem Monitor. Tous droits réservés.</p>
          </div>
        </div>
      </footer>
    </div>
  )
}
