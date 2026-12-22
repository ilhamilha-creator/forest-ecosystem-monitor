"use client"

import { useState } from "react"
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Leaf, Mail, Phone, MapPin, Send, CheckCircle } from "lucide-react"
import Link from "next/link"

export default function ContactPage() {
  const [formData, setFormData] = useState({
    name: "",
    email: "",
    subject: "",
    message: ""
  })
  const [submitted, setSubmitted] = useState(false)

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault()
    // TODO: Implement form submission
    setSubmitted(true)
    setTimeout(() => setSubmitted(false), 3000)
  }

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
            <Link href="/about">
              <Button variant="ghost" className="font-medium">À propos</Button>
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
            Contactez-<span className="text-gradient">Nous</span>
          </h1>
          <p className="text-xl text-gray-600 dark:text-gray-300 mb-8 leading-relaxed">
            Notre équipe est là pour répondre à toutes vos questions et vous accompagner dans votre projet de surveillance forestière.
          </p>
        </div>
      </section>

      {/* Contact Content */}
      <section className="container mx-auto px-4 py-16">
        <div className="grid lg:grid-cols-2 gap-12">
          {/* Contact Form */}
          <div className="animate-slide-in-left">
            <Card className="border-2 border-green-100 dark:border-green-900 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm shadow-xl">
              <CardHeader>
                <CardTitle className="text-3xl">Envoyez-nous un message</CardTitle>
                <CardDescription className="text-base">
                  Remplissez le formulaire ci-dessous et nous vous répondrons dans les 24 heures
                </CardDescription>
              </CardHeader>
              <CardContent>
                {submitted ? (
                  <div className="text-center py-12 animate-scale-in">
                    <CheckCircle className="h-16 w-16 text-green-600 mx-auto mb-4" />
                    <h3 className="text-2xl font-bold text-gray-900 dark:text-white mb-2">
                      Message Envoyé!
                    </h3>
                    <p className="text-gray-600 dark:text-gray-300">
                      Nous vous répondrons dans les plus brefs délais.
                    </p>
                  </div>
                ) : (
                  <form onSubmit={handleSubmit} className="space-y-6">
                    <div className="space-y-2">
                      <label htmlFor="name" className="text-sm font-medium text-gray-900 dark:text-white">
                        Nom complet
                      </label>
                      <input
                        id="name"
                        type="text"
                        placeholder="Jean Dupont"
                        value={formData.name}
                        onChange={(e) => setFormData({...formData, name: e.target.value})}
                        className="w-full px-4 py-3 border-2 border-gray-200 dark:border-gray-700 rounded-xl focus:outline-none focus:border-green-500 dark:focus:border-green-500 bg-white dark:bg-gray-900 text-gray-900 dark:text-white transition-all"
                        required
                      />
                    </div>

                    <div className="space-y-2">
                      <label htmlFor="email" className="text-sm font-medium text-gray-900 dark:text-white">
                        Email
                      </label>
                      <input
                        id="email"
                        type="email"
                        placeholder="jean.dupont@example.com"
                        value={formData.email}
                        onChange={(e) => setFormData({...formData, email: e.target.value})}
                        className="w-full px-4 py-3 border-2 border-gray-200 dark:border-gray-700 rounded-xl focus:outline-none focus:border-green-500 dark:focus:border-green-500 bg-white dark:bg-gray-900 text-gray-900 dark:text-white transition-all"
                        required
                      />
                    </div>

                    <div className="space-y-2">
                      <label htmlFor="subject" className="text-sm font-medium text-gray-900 dark:text-white">
                        Sujet
                      </label>
                      <select
                        id="subject"
                        value={formData.subject}
                        onChange={(e) => setFormData({...formData, subject: e.target.value})}
                        className="w-full px-4 py-3 border-2 border-gray-200 dark:border-gray-700 rounded-xl focus:outline-none focus:border-green-500 dark:focus:border-green-500 bg-white dark:bg-gray-900 text-gray-900 dark:text-white transition-all"
                        required
                      >
                        <option value="">Sélectionnez un sujet</option>
                        <option value="demo">Demande de démo</option>
                        <option value="pricing">Questions sur les tarifs</option>
                        <option value="support">Support technique</option>
                        <option value="partnership">Partenariat</option>
                        <option value="other">Autre</option>
                      </select>
                    </div>

                    <div className="space-y-2">
                      <label htmlFor="message" className="text-sm font-medium text-gray-900 dark:text-white">
                        Message
                      </label>
                      <textarea
                        id="message"
                        placeholder="Décrivez votre besoin ou votre question..."
                        value={formData.message}
                        onChange={(e) => setFormData({...formData, message: e.target.value})}
                        rows={6}
                        className="w-full px-4 py-3 border-2 border-gray-200 dark:border-gray-700 rounded-xl focus:outline-none focus:border-green-500 dark:focus:border-green-500 bg-white dark:bg-gray-900 text-gray-900 dark:text-white transition-all resize-none"
                        required
                      />
                    </div>

                    <Button
                      type="submit"
                      className="w-full bg-gradient-to-r from-green-600 to-emerald-600 hover:from-green-700 hover:to-emerald-700 text-lg py-6 shadow-lg hover:shadow-xl transition-all"
                    >
                      <Send className="mr-2 h-5 w-5" />
                      Envoyer le Message
                    </Button>
                  </form>
                )}
              </CardContent>
            </Card>
          </div>

          {/* Contact Info */}
          <div className="space-y-6 animate-slide-in-right">
            <Card className="border-2 border-green-100 dark:border-green-900 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm shadow-xl card-hover">
              <CardContent className="p-6">
                <div className="flex items-start gap-4">
                  <div className="w-14 h-14 bg-gradient-to-br from-green-500 to-emerald-500 rounded-xl flex items-center justify-center flex-shrink-0 shadow-lg">
                    <Mail className="h-7 w-7 text-white" />
                  </div>
                  <div>
                    <h3 className="text-xl font-bold text-gray-900 dark:text-white mb-2">Email</h3>
                    <p className="text-gray-600 dark:text-gray-300 mb-1">contact@forest-monitor.com</p>
                    <p className="text-gray-600 dark:text-gray-300">support@forest-monitor.com</p>
                  </div>
                </div>
              </CardContent>
            </Card>

            <Card className="border-2 border-green-100 dark:border-green-900 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm shadow-xl card-hover">
              <CardContent className="p-6">
                <div className="flex items-start gap-4">
                  <div className="w-14 h-14 bg-gradient-to-br from-blue-500 to-cyan-500 rounded-xl flex items-center justify-center flex-shrink-0 shadow-lg">
                    <Phone className="h-7 w-7 text-white" />
                  </div>
                  <div>
                    <h3 className="text-xl font-bold text-gray-900 dark:text-white mb-2">Téléphone</h3>
                    <p className="text-gray-600 dark:text-gray-300 mb-1">+33 1 23 45 67 89</p>
                    <p className="text-sm text-gray-500 dark:text-gray-400">Lun-Ven, 9h-18h (CET)</p>
                  </div>
                </div>
              </CardContent>
            </Card>

            <Card className="border-2 border-green-100 dark:border-green-900 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm shadow-xl card-hover">
              <CardContent className="p-6">
                <div className="flex items-start gap-4">
                  <div className="w-14 h-14 bg-gradient-to-br from-purple-500 to-pink-500 rounded-xl flex items-center justify-center flex-shrink-0 shadow-lg">
                    <MapPin className="h-7 w-7 text-white" />
                  </div>
                  <div>
                    <h3 className="text-xl font-bold text-gray-900 dark:text-white mb-2">Adresse</h3>
                    <p className="text-gray-600 dark:text-gray-300 mb-1">
                      123 Avenue des Forêts
                    </p>
                    <p className="text-gray-600 dark:text-gray-300">
                      75001 Paris, France
                    </p>
                  </div>
                </div>
              </CardContent>
            </Card>

            {/* Map Placeholder */}
            <Card className="border-2 border-green-100 dark:border-green-900 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm shadow-xl overflow-hidden">
              <CardContent className="p-0">
                <div className="aspect-video bg-gradient-to-br from-green-100 to-emerald-100 dark:from-green-800 dark:to-emerald-800 flex items-center justify-center relative">
                  <div className="absolute inset-0 bg-leaf-pattern opacity-20"></div>
                  <div className="relative z-10 text-center">
                    <MapPin className="h-16 w-16 text-green-600 mx-auto mb-4 animate-float" />
                    <p className="text-lg font-medium text-gray-900 dark:text-white">
                      Notre Bureau
                    </p>
                    <p className="text-sm text-gray-600 dark:text-gray-300">
                      Paris, France
                    </p>
                  </div>
                </div>
              </CardContent>
            </Card>

            {/* FAQ CTA */}
            <Card className="border-2 border-green-100 dark:border-green-900 bg-gradient-to-br from-green-600 to-emerald-600 shadow-xl">
              <CardContent className="p-6 text-center">
                <h3 className="text-xl font-bold text-white mb-2">
                  Vous avez des questions?
                </h3>
                <p className="text-green-100 mb-4">
                  Consultez notre FAQ pour trouver des réponses rapides
                </p>
                <Button variant="outline" className="border-2 border-white text-white hover:bg-white/10">
                  Voir la FAQ
                </Button>
              </CardContent>
            </Card>
          </div>
        </div>
      </section>

      {/* Social Proof */}
      <section className="container mx-auto px-4 py-16">
        <div className="bg-gradient-to-br from-gray-900 to-gray-800 rounded-3xl p-12 shadow-2xl relative overflow-hidden">
          <div className="absolute inset-0 bg-leaf-pattern opacity-5"></div>
          <div className="relative z-10 text-center">
            <h2 className="text-3xl font-bold text-white mb-8">
              Ils Nous Font Confiance
            </h2>
            <div className="grid grid-cols-2 md:grid-cols-4 gap-8 items-center opacity-60">
              {['Ministère Environnement', 'ONF', 'WWF', 'Greenpeace'].map((org, index) => (
                <div key={index} className="text-white font-bold text-xl">
                  {org}
                </div>
              ))}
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
