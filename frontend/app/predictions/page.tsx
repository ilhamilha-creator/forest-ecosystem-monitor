"use client"

import { useState } from "react"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Badge } from "@/components/ui/badge"
import { Leaf, Flame, Droplets, AlertTriangle, Activity, TrendingUp, Calendar, MapPin, Sparkles } from "lucide-react"
import Link from "next/link"

export default function PredictionsPage() {
  const [selectedDisaster, setSelectedDisaster] = useState("all")

  const predictions = [
    {
      id: 1,
      disasterType: "wildfire",
      probability: 0.85,
      severity: "high",
      confidence: 0.92,
      location: "Forêt du Nord",
      lat: 48.8566,
      lon: 2.3522,
      predictedAt: "2024-01-09T14:30:00",
      model: "Random Forest v2.1",
      recommendation: "Surveillance accrue nécessaire. Préparer équipements de lutte incendie."
    },
    {
      id: 2,
      disasterType: "drought",
      probability: 0.67,
      severity: "medium",
      confidence: 0.88,
      location: "Forêt de l'Est",
      lat: 48.8738,
      lon: 2.2950,
      predictedAt: "2024-01-09T13:45:00",
      model: "XGBoost v1.3",
      recommendation: "Conseils économie eau. Surveillance végétation."
    },
    {
      id: 3,
      disasterType: "wildfire",
      probability: 0.92,
      severity: "critical",
      confidence: 0.95,
      location: "Forêt du Sud",
      lat: 48.8200,
      lon: 2.3100,
      predictedAt: "2024-01-09T12:15:00",
      model: "LSTM v1.0",
      recommendation: "Évacuation immédiate recommandée. Déployer équipes de lutte contre les incendies."
    },
    {
      id: 4,
      disasterType: "deforestation",
      probability: 0.45,
      severity: "low",
      confidence: 0.75,
      location: "Forêt de l'Ouest",
      lat: 48.8900,
      lon: 2.3400,
      predictedAt: "2024-01-09T11:30:00",
      model: "Random Forest v2.1",
      recommendation: "Surveillance normale. Maintenir prévention."
    },
    {
      id: 5,
      disasterType: "flood",
      probability: 0.72,
      severity: "high",
      confidence: 0.89,
      location: "Vallée du Rhin",
      lat: 48.8400,
      lon: 2.3200,
      predictedAt: "2024-01-09T10:00:00",
      model: "XGBoost v1.3",
      recommendation: "Préparer barrières anti-inondation. Évacuer zones à risque."
    }
  ]

  const disasterInfo = {
    wildfire: {
      icon: Flame,
      label: "Incendie",
      color: "from-red-500 to-orange-500",
      bg: "bg-red-100 dark:bg-red-900/30"
    },
    drought: {
      icon: Droplets,
      label: "Sécheresse",
      color: "from-yellow-500 to-amber-500",
      bg: "bg-yellow-100 dark:bg-yellow-900/30"
    },
    deforestation: {
      icon: Activity,
      label: "Déforestation",
      color: "from-green-500 to-emerald-500",
      bg: "bg-green-100 dark:bg-green-900/30"
    },
    flood: {
      icon: Droplets,
      label: "Inondation",
      color: "from-blue-500 to-cyan-500",
      bg: "bg-blue-100 dark:bg-blue-900/30"
    },
    storm: {
      icon: Activity,
      label: "Tempête",
      color: "from-gray-500 to-slate-500",
      bg: "bg-gray-100 dark:bg-gray-900/30"
    }
  }

  const severityColors = {
    low: "bg-green-500",
    medium: "bg-yellow-500",
    high: "bg-orange-500",
    critical: "bg-red-500"
  }

  const filteredPredictions = selectedDisaster === "all"
    ? predictions
    : predictions.filter(p => p.disasterType === selectedDisaster)

  return (
    <div className="min-h-screen bg-gradient-to-br from-green-50 via-emerald-50 to-teal-50 dark:from-gray-900 dark:via-gray-800 dark:to-gray-900 bg-forest-pattern">
      {/* Header */}
      <header className="border-b bg-white/80 dark:bg-gray-900/80 backdrop-blur-md sticky top-0 z-50 shadow-sm">
        <div className="container mx-auto px-4 py-4 flex items-center justify-between">
          <Link href="/dashboard" className="flex items-center gap-3">
            <Leaf className="h-10 w-10 text-green-600" />
            <div>
              <h1 className="text-2xl font-bold text-gray-900 dark:text-white">
                Forest Monitor
              </h1>
              <p className="text-xs text-green-600 dark:text-green-400">Intelligent Ecosystem Protection</p>
            </div>
          </Link>
          <nav className="flex gap-2">
            <Link href="/dashboard">
              <Button variant="ghost" className="font-medium">Dashboard</Button>
            </Link>
            <Button className="bg-gradient-to-r from-green-600 to-emerald-600 hover:from-green-700 hover:to-emerald-700">
              <Sparkles className="mr-2 h-4 w-4" />
              Nouvelle Prédiction
            </Button>
          </nav>
        </div>
      </header>

      {/* Page Content */}
      <section className="container mx-auto px-4 py-8">
        {/* Page Header */}
        <div className="mb-8 animate-slide-up">
          <h1 className="text-4xl font-bold text-gray-900 dark:text-white mb-2">
            Prédictions IA
          </h1>
          <p className="text-lg text-gray-600 dark:text-gray-300">
            Analyse et prévision des risques environnementaux par intelligence artificielle
          </p>
        </div>

        {/* Stats Cards */}
        <div className="grid md:grid-cols-4 gap-6 mb-8">
          <Card className="border-2 border-green-100 dark:border-green-900 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm card-hover animate-scale-in">
            <CardHeader className="pb-3">
              <CardTitle className="text-sm font-medium text-gray-600 dark:text-gray-400">
                Prédictions Aujourd'hui
              </CardTitle>
            </CardHeader>
            <CardContent>
              <div className="text-3xl font-bold text-gray-900 dark:text-white">156</div>
              <p className="text-xs text-green-600 mt-1">+23 vs hier</p>
            </CardContent>
          </Card>

          <Card className="border-2 border-green-100 dark:border-green-900 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm card-hover animate-scale-in" style={{ animationDelay: '0.1s' }}>
            <CardHeader className="pb-3">
              <CardTitle className="text-sm font-medium text-gray-600 dark:text-gray-400">
                Risques Critiques
              </CardTitle>
            </CardHeader>
            <CardContent>
              <div className="text-3xl font-bold text-red-600">3</div>
              <p className="text-xs text-gray-500 mt-1">Action immédiate requise</p>
            </CardContent>
          </Card>

          <Card className="border-2 border-green-100 dark:border-green-900 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm card-hover animate-scale-in" style={{ animationDelay: '0.2s' }}>
            <CardHeader className="pb-3">
              <CardTitle className="text-sm font-medium text-gray-600 dark:text-gray-400">
                Précision Moyenne
              </CardTitle>
            </CardHeader>
            <CardContent>
              <div className="text-3xl font-bold text-green-600">94.2%</div>
              <p className="text-xs text-gray-500 mt-1">Tous modèles confondus</p>
            </CardContent>
          </Card>

          <Card className="border-2 border-green-100 dark:border-green-900 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm card-hover animate-scale-in" style={{ animationDelay: '0.3s' }}>
            <CardHeader className="pb-3">
              <CardTitle className="text-sm font-medium text-gray-600 dark:text-gray-400">
                Modèles Actifs
              </CardTitle>
            </CardHeader>
            <CardContent>
              <div className="text-3xl font-bold text-blue-600">5</div>
              <p className="text-xs text-gray-500 mt-1">ML + Deep Learning</p>
            </CardContent>
          </Card>
        </div>

        {/* Filter Tabs */}
        <div className="flex gap-2 mb-8 overflow-x-auto pb-2">
          <Button
            variant={selectedDisaster === "all" ? "default" : "outline"}
            onClick={() => setSelectedDisaster("all")}
            className={selectedDisaster === "all" ? "bg-green-600 hover:bg-green-700" : ""}
          >
            Tous les Risques
          </Button>
          {Object.entries(disasterInfo).map(([key, info]) => {
            const Icon = info.icon
            return (
              <Button
                key={key}
                variant={selectedDisaster === key ? "default" : "outline"}
                onClick={() => setSelectedDisaster(key)}
                className={selectedDisaster === key ? `bg-gradient-to-r ${info.color}` : ""}
              >
                <Icon className="mr-2 h-4 w-4" />
                {info.label}
              </Button>
            )
          })}
        </div>

        {/* Predictions List */}
        <div className="space-y-6">
          {filteredPredictions.map((prediction, index) => {
            const info = disasterInfo[prediction.disasterType as keyof typeof disasterInfo]
            const Icon = info.icon

            return (
              <Card
                key={prediction.id}
                className={`border-2 ${prediction.severity === 'critical' ? 'border-red-500 dark:border-red-500' : 'border-green-100 dark:border-green-900'} bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm card-hover animate-slide-up`}
                style={{ animationDelay: `${index * 0.1}s` }}
              >
                <CardHeader>
                  <div className="flex items-start justify-between">
                    <div className="flex items-center gap-4">
                      <div className={`w-16 h-16 bg-gradient-to-br ${info.color} rounded-xl flex items-center justify-center shadow-lg`}>
                        <Icon className="h-8 w-8 text-white" />
                      </div>
                      <div>
                        <CardTitle className="text-2xl">{info.label}</CardTitle>
                        <CardDescription className="flex items-center gap-2 text-base">
                          <MapPin className="h-4 w-4" />
                          {prediction.location}
                        </CardDescription>
                      </div>
                    </div>
                    <div className="flex items-center gap-3">
                      <Badge className={`${severityColors[prediction.severity as keyof typeof severityColors]} text-white text-base px-4 py-1`}>
                        {prediction.severity.toUpperCase()}
                      </Badge>
                      <div className="text-right">
                        <div className="text-3xl font-bold text-gray-900 dark:text-white">
                          {(prediction.probability * 100).toFixed(0)}%
                        </div>
                        <p className="text-xs text-gray-500">Probabilité</p>
                      </div>
                    </div>
                  </div>
                </CardHeader>
                <CardContent>
                  <div className="grid md:grid-cols-3 gap-6 mb-6">
                    <div>
                      <p className="text-sm text-gray-500 mb-1">Confiance du modèle</p>
                      <div className="flex items-center gap-2">
                        <div className="flex-1 h-2 bg-gray-200 dark:bg-gray-700 rounded-full overflow-hidden">
                          <div
                            className="h-full bg-gradient-to-r from-green-500 to-emerald-500 transition-all"
                            style={{ width: `${prediction.confidence * 100}%` }}
                          />
                        </div>
                        <span className="text-sm font-medium text-gray-900 dark:text-white">
                          {(prediction.confidence * 100).toFixed(0)}%
                        </span>
                      </div>
                    </div>

                    <div>
                      <p className="text-sm text-gray-500 mb-1">Modèle utilisé</p>
                      <p className="text-sm font-medium text-gray-900 dark:text-white flex items-center gap-2">
                        <Sparkles className="h-4 w-4 text-purple-500" />
                        {prediction.model}
                      </p>
                    </div>

                    <div>
                      <p className="text-sm text-gray-500 mb-1">Prédit le</p>
                      <p className="text-sm font-medium text-gray-900 dark:text-white flex items-center gap-2">
                        <Calendar className="h-4 w-4 text-gray-500" />
                        {new Date(prediction.predictedAt).toLocaleString('fr-FR')}
                      </p>
                    </div>
                  </div>

                  <div className={`p-4 rounded-xl ${info.bg} mb-6`}>
                    <p className="text-sm font-medium text-gray-900 dark:text-white mb-2">
                      <TrendingUp className="inline h-4 w-4 mr-2" />
                      Recommandation
                    </p>
                    <p className="text-sm text-gray-700 dark:text-gray-300">
                      {prediction.recommendation}
                    </p>
                  </div>

                  <div className="flex gap-3">
                    <Button className="flex-1 bg-gradient-to-r from-green-600 to-emerald-600 hover:from-green-700 hover:to-emerald-700">
                      Voir Détails
                    </Button>
                    <Button variant="outline" className="flex-1">
                      Historique
                    </Button>
                    <Button variant="outline" className="flex-1">
                      Exporter
                    </Button>
                  </div>
                </CardContent>
              </Card>
            )
          })}
        </div>

        {/* Empty State */}
        {filteredPredictions.length === 0 && (
          <Card className="border-2 border-dashed border-gray-300 dark:border-gray-700 bg-white/50 dark:bg-gray-800/50 backdrop-blur-sm">
            <CardContent className="py-12 text-center">
              <Sparkles className="h-16 w-16 text-gray-400 mx-auto mb-4" />
              <h3 className="text-xl font-bold text-gray-900 dark:text-white mb-2">
                Aucune prédiction trouvée
              </h3>
              <p className="text-gray-600 dark:text-gray-300 mb-4">
                Sélectionnez un autre type de catastrophe ou attendez de nouvelles prédictions
              </p>
              <Button onClick={() => setSelectedDisaster("all")}>
                Voir toutes les prédictions
              </Button>
            </CardContent>
          </Card>
        )}
      </section>
    </div>
  )
}
