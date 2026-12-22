"use client"

import { Button } from "@/components/ui/button"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Leaf, Target, Users, Award, Globe, Shield, TreePine, Droplets, Flame, Zap, MessageSquare, Map } from "lucide-react"
import Link from "next/link"

export default function AboutPage() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-green-50 via-emerald-50 to-teal-50 dark:from-gray-900 dark:via-gray-800 dark:to-gray-900 bg-forest-pattern">
      {/* Header */}
      <header className="border-b bg-white/80 dark:bg-gray-900/80 backdrop-blur-md sticky top-0 z-50 shadow-sm">
        <div className="container mx-auto px-4 py-4 flex items-center justify-between">
          <Link href="/" className="flex items-center gap-3">
            <Leaf className="h-10 w-10 text-green-600" />
            <div>
              <h1 className="text-2xl font-bold text-gray-900 dark:text-white">
                Forest Monitor
              </h1>
              <p className="text-xs text-green-600 dark:text-green-400">Intelligent Ecosystem Protection</p>
            </div>
          </Link>
          <nav className="flex gap-2">
            <Link href="/">
              <Button variant="ghost" className="font-medium">Accueil</Button>
            </Link>
            <Link href="/contact">
              <Button variant="ghost" className="font-medium">Contact</Button>
            </Link>
            <Link href="/login">
              <Button variant="ghost" className="font-medium">Connexion</Button>
            </Link>
            <Link href="/register">
              <Button className="bg-gradient-to-r from-green-600 to-emerald-600 hover:from-green-700 hover:to-emerald-700">
                S'inscrire
              </Button>
            </Link>
          </nav>
        </div>
      </header>

      {/* Hero Section */}
      <section className="container mx-auto px-4 py-20">
        <div className="max-w-4xl mx-auto text-center animate-slide-up">
          <h1 className="text-5xl md:text-6xl font-bold text-gray-900 dark:text-white mb-6">
            À Propos de <span className="text-gradient">Forest Monitor</span>
          </h1>
          <p className="text-xl text-gray-600 dark:text-gray-300 mb-8 leading-relaxed">
            Nous sommes une équipe passionnée par la protection des écosystèmes forestiers grâce à l'intelligence artificielle et aux technologies IoT de pointe.
          </p>
        </div>
      </section>

      {/* Mission Section */}
      <section className="container mx-auto px-4 py-16">
        <div className="grid md:grid-cols-2 gap-12 items-center">
          <div className="animate-slide-in-left">
            <div className="relative">
              <div className="bg-gradient-to-br from-green-200 via-emerald-200 to-teal-200 dark:from-green-900/30 dark:via-emerald-900/30 dark:to-teal-900/30 rounded-3xl p-8 shadow-2xl glass">
                <div className="aspect-square bg-gradient-to-br from-green-100 to-emerald-100 dark:from-green-800 dark:to-emerald-800 rounded-2xl flex items-center justify-center relative overflow-hidden">
                  <div className="absolute inset-0 bg-leaf-pattern opacity-30"></div>
                  <div className="relative z-10 text-center">
                    <TreePine className="h-32 w-32 text-green-600 mx-auto mb-4 animate-float" />
                    <p className="text-2xl font-bold text-gray-900 dark:text-white">Protéger la Nature</p>
                  </div>
                </div>
              </div>
            </div>
          </div>
          <div className="animate-slide-in-right">
            <h2 className="text-4xl font-bold text-gray-900 dark:text-white mb-6">
              Notre Mission
            </h2>
            <p className="text-lg text-gray-600 dark:text-gray-300 mb-6 leading-relaxed">
              Forest Monitor a pour mission de fournir aux organisations environnementales, aux gouvernements et aux chercheurs les outils nécessaires pour surveiller, protéger et préserver les écosystèmes forestiers du monde entier.
            </p>
            <p className="text-lg text-gray-600 dark:text-gray-300 mb-8 leading-relaxed">
              Grâce à l'intelligence artificielle et aux capteurs IoT avancés, nous permettons une détection précoce des menaces (incendies, sécheresses, déforestation) et une prise de décision éclairée pour une intervention rapide et efficace.
            </p>
            <div className="flex gap-4">
              <Link href="/contact">
                <Button className="bg-gradient-to-r from-green-600 to-emerald-600 hover:from-green-700 hover:to-emerald-700">
                  Nous Contacter
                </Button>
              </Link>
              <Link href="/register">
                <Button variant="outline" className="border-2">
                  Essayer Gratuitement
                </Button>
              </Link>
            </div>
          </div>
        </div>
      </section>

      {/* Values Section */}
      <section className="container mx-auto px-4 py-16">
        <div className="text-center mb-12 animate-slide-up">
          <h2 className="text-4xl font-bold text-gray-900 dark:text-white mb-4">
            Nos Valeurs
          </h2>
          <p className="text-xl text-gray-600 dark:text-gray-300 max-w-2xl mx-auto">
            Les principes qui guident notre action chaque jour
          </p>
        </div>

        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-6">
          <Card className="border-2 border-green-100 dark:border-green-900 hover:border-green-500 dark:hover:border-green-500 transition-all card-hover bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm">
            <CardHeader>
              <div className="w-16 h-16 bg-gradient-to-br from-green-500 to-emerald-500 rounded-2xl flex items-center justify-center mb-4 shadow-lg">
                <Target className="h-8 w-8 text-white" />
              </div>
              <CardTitle className="text-xl">Innovation</CardTitle>
              <CardDescription className="text-base">
                Nous utilisons les dernières technologies de l'IA et de l'IoT pour offrir des solutions de pointe
              </CardDescription>
            </CardHeader>
          </Card>

          <Card className="border-2 border-green-100 dark:border-green-900 hover:border-green-500 dark:hover:border-green-500 transition-all card-hover bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm">
            <CardHeader>
              <div className="w-16 h-16 bg-gradient-to-br from-blue-500 to-cyan-500 rounded-2xl flex items-center justify-center mb-4 shadow-lg">
                <Shield className="h-8 w-8 text-white" />
              </div>
              <CardTitle className="text-xl">Fiabilité</CardTitle>
              <CardDescription className="text-base">
                Nos systèmes sont conçus pour une disponibilité 24/7 avec une précision de 98%
              </CardDescription>
            </CardHeader>
          </Card>

          <Card className="border-2 border-green-100 dark:border-green-900 hover:border-green-500 dark:hover:border-green-500 transition-all card-hover bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm">
            <CardHeader>
              <div className="w-16 h-16 bg-gradient-to-br from-purple-500 to-pink-500 rounded-2xl flex items-center justify-center mb-4 shadow-lg">
                <Users className="h-8 w-8 text-white" />
              </div>
              <CardTitle className="text-xl">Collaboration</CardTitle>
              <CardDescription className="text-base">
                Nous travaillons en étroite collaboration avec les communautés locales et les chercheurs
              </CardDescription>
            </CardHeader>
          </Card>

          <Card className="border-2 border-green-100 dark:border-green-900 hover:border-green-500 dark:hover:border-green-500 transition-all card-hover bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm">
            <CardHeader>
              <div className="w-16 h-16 bg-gradient-to-br from-yellow-500 to-orange-500 rounded-2xl flex items-center justify-center mb-4 shadow-lg">
                <Globe className="h-8 w-8 text-white" />
              </div>
              <CardTitle className="text-xl">Durabilité</CardTitle>
              <CardDescription className="text-base">
                Engagés pour un avenir vert, nous minimisons notre empreinte environnementale
              </CardDescription>
            </CardHeader>
          </Card>
        </div>
      </section>

      {/* Technology Section */}
      <section className="container mx-auto px-4 py-16">
        <div className="bg-gradient-to-br from-gray-900 to-gray-800 rounded-3xl p-12 shadow-2xl relative overflow-hidden">
          <div className="absolute inset-0 bg-leaf-pattern opacity-5"></div>
          <div className="relative z-10">
            <div className="text-center mb-12">
              <h2 className="text-4xl font-bold text-white mb-4">
                Notre Technologie
              </h2>
              <p className="text-xl text-gray-300 max-w-2xl mx-auto">
                Une stack technologique moderne et robuste pour des performances optimales
              </p>
            </div>

            <div className="grid md:grid-cols-3 gap-8">
              <div className="text-center animate-scale-in">
                <div className="w-20 h-20 bg-gradient-to-br from-green-500 to-emerald-500 rounded-2xl flex items-center justify-center mx-auto mb-4 shadow-lg">
                  <Zap className="h-10 w-10 text-white" />
                </div>
                <h3 className="text-xl font-bold text-white mb-2">IoT & Capteurs</h3>
                <p className="text-gray-300">
                  500+ capteurs connectés via MQTT pour une surveillance en temps réel
                </p>
              </div>

              <div className="text-center animate-scale-in" style={{ animationDelay: '0.1s' }}>
                <div className="w-20 h-20 bg-gradient-to-br from-blue-500 to-cyan-500 rounded-2xl flex items-center justify-center mx-auto mb-4 shadow-lg">
                  <Flame className="h-10 w-10 text-white" />
                </div>
                <h3 className="text-xl font-bold text-white mb-2">Intelligence Artificielle</h3>
                <p className="text-gray-300">
                  Modèles ML avancés (Random Forest, XGBoost, LSTM) pour la prédiction des risques
                </p>
              </div>

              <div className="text-center animate-scale-in" style={{ animationDelay: '0.2s' }}>
                <div className="w-20 h-20 bg-gradient-to-br from-purple-500 to-pink-500 rounded-2xl flex items-center justify-center mx-auto mb-4 shadow-lg">
                  <Map className="h-10 w-10 text-white" />
                </div>
                <h3 className="text-xl font-bold text-white mb-2">Cartographie</h3>
                <p className="text-gray-300">
                  PostGIS pour données spatiales, visualisation interactive et heatmaps
                </p>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Features Detail Section */}
      <section className="container mx-auto px-4 py-16">
        <div className="text-center mb-12 animate-slide-up">
          <h2 className="text-4xl font-bold text-gray-900 dark:text-white mb-4">
            Ce Que Nous Offrons
          </h2>
          <p className="text-xl text-gray-600 dark:text-gray-300 max-w-2xl mx-auto">
            Une suite complète de fonctionnalités pour la surveillance forestière
          </p>
        </div>

        <div className="grid md:grid-cols-2 gap-8">
          <div className="flex gap-4 p-6 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm rounded-2xl shadow-lg hover:shadow-xl transition-all card-hover">
            <div className="w-16 h-16 bg-gradient-to-br from-red-500 to-orange-500 rounded-xl flex items-center justify-center flex-shrink-0">
              <Flame className="h-8 w-8 text-white" />
            </div>
            <div>
              <h3 className="text-xl font-bold text-gray-900 dark:text-white mb-2">Détection Incendies</h3>
              <p className="text-gray-600 dark:text-gray-300">
                Surveillance en temps réel avec alertes automatiques et prédictions basées sur les conditions météo
              </p>
            </div>
          </div>

          <div className="flex gap-4 p-6 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm rounded-2xl shadow-lg hover:shadow-xl transition-all card-hover">
            <div className="w-16 h-16 bg-gradient-to-br from-yellow-500 to-amber-500 rounded-xl flex items-center justify-center flex-shrink-0">
              <Droplets className="h-8 w-8 text-white" />
            </div>
            <div>
              <h3 className="text-xl font-bold text-gray-900 dark:text-white mb-2">Suivi Sécheresse</h3>
              <p className="text-gray-600 dark:text-gray-300">
                Analyse de l'humidité du sol, des précipitations et des niveaux d'eau pour prédire les sécheresses
              </p>
            </div>
          </div>

          <div className="flex gap-4 p-6 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm rounded-2xl shadow-lg hover:shadow-xl transition-all card-hover">
            <div className="w-16 h-16 bg-gradient-to-br from-green-500 to-emerald-500 rounded-xl flex items-center justify-center flex-shrink-0">
              <TreePine className="h-8 w-8 text-white" />
            </div>
            <div>
              <h3 className="text-xl font-bold text-gray-900 dark:text-white mb-2">Surveillance Déforestation</h3>
              <p className="text-gray-600 dark:text-gray-300">
                Détection des changements de couverture forestière via satellite et capteurs au sol
              </p>
            </div>
          </div>

          <div className="flex gap-4 p-6 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm rounded-2xl shadow-lg hover:shadow-xl transition-all card-hover">
            <div className="w-16 h-16 bg-gradient-to-br from-blue-500 to-cyan-500 rounded-xl flex items-center justify-center flex-shrink-0">
              <MessageSquare className="h-8 w-8 text-white" />
            </div>
            <div>
              <h3 className="text-xl font-bold text-gray-900 dark:text-white mb-2">Assistant IA</h3>
              <p className="text-gray-600 dark:text-gray-300">
                Chatbot intelligent multilingue pour répondre aux questions et fournir des recommandations
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* Team Section */}
      <section className="container mx-auto px-4 py-16">
        <div className="text-center mb-12 animate-slide-up">
          <h2 className="text-4xl font-bold text-gray-900 dark:text-white mb-4">
            Notre Équipe
          </h2>
          <p className="text-xl text-gray-600 dark:text-gray-300 max-w-2xl mx-auto">
            Des experts passionnés unis par une mission commune
          </p>
        </div>

        <div className="grid md:grid-cols-3 gap-8">
          {[
            { name: "Dr. Marie Laurent", role: "CEO & Fondatrice", desc: "Expert en écologie forestière avec 15 ans d'expérience" },
            { name: "Pierre Martin", role: "CTO", desc: "Spécialiste en IA et systèmes distribués" },
            { name: "Sophie Dubois", role: "Lead Data Scientist", desc: "Doctorat en machine learning appliqué à l'environnement" }
          ].map((member, index) => (
            <Card key={index} className="border-2 border-green-100 dark:border-green-900 hover:border-green-500 dark:hover:border-green-500 transition-all card-hover bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm animate-scale-in" style={{ animationDelay: `${index * 0.1}s` }}>
              <CardHeader>
                <div className="w-24 h-24 bg-gradient-to-br from-green-200 to-emerald-200 dark:from-green-700 dark:to-emerald-700 rounded-full mx-auto mb-4 flex items-center justify-center">
                  <Users className="h-12 w-12 text-green-600 dark:text-green-200" />
                </div>
                <CardTitle className="text-xl text-center">{member.name}</CardTitle>
                <CardDescription className="text-center text-base font-medium text-green-600 dark:text-green-400">
                  {member.role}
                </CardDescription>
                <CardDescription className="text-center">
                  {member.desc}
                </CardDescription>
              </CardHeader>
            </Card>
          ))}
        </div>
      </section>

      {/* CTA Section */}
      <section className="container mx-auto px-4 py-24">
        <div className="bg-gradient-to-br from-green-600 via-emerald-600 to-teal-600 rounded-3xl p-12 shadow-2xl relative overflow-hidden text-center">
          <div className="absolute inset-0 bg-leaf-pattern opacity-10"></div>
          <div className="relative z-10">
            <h2 className="text-4xl md:text-5xl font-bold text-white mb-6">
              Rejoignez Notre Mission
            </h2>
            <p className="text-xl text-green-100 mb-8 max-w-2xl mx-auto">
              Ensemble, nous pouvons protéger les forêts pour les générations futures
            </p>
            <div className="flex flex-col sm:flex-row gap-4 justify-center">
              <Link href="/register">
                <Button size="lg" className="bg-white text-green-600 hover:bg-gray-100 text-lg px-10 py-6 shadow-xl">
                  Commencer Maintenant
                </Button>
              </Link>
              <Link href="/contact">
                <Button size="lg" variant="outline" className="border-2 border-white text-white hover:bg-white/10 text-lg px-10 py-6">
                  Nous Contacter
                </Button>
              </Link>
            </div>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="border-t bg-white dark:bg-gray-900 mt-16">
        <div className="container mx-auto px-4 py-12">
          <div className="text-center text-gray-600 dark:text-gray-400">
            <p>© 2024 Forest Ecosystem Monitor. Tous droits réservés.</p>
          </div>
        </div>
      </footer>
    </div>
  )
}
