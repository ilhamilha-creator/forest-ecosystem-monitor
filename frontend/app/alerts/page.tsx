"use client"

import { useState } from "react"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Badge } from "@/components/ui/badge"
import { Leaf, AlertTriangle, Bell, CheckCircle, Clock, MapPin, Flame, Droplets, Activity, Filter, X } from "lucide-react"
import Link from "next/link"

export default function AlertsPage() {
  const [filterStatus, setFilterStatus] = useState("all")

  const alerts = [
    {
      id: 1,
      title: "Température Critique - Capteur #45",
      description: "Température de 45°C détectée, seuil critique dépassé",
      type: "wildfire",
      level: "critical",
      status: "open",
      location: "Forêt du Nord",
      lat: 48.8566,
      lon: 2.3522,
      triggeredAt: "2024-01-09T14:30:00",
      sensorId: 45,
      actionTaken: null
    },
    {
      id: 2,
      title: "Niveau de Fumée Élevé",
      description: "Concentration de fumée de 350 PPM détectée",
      type: "wildfire",
      level: "high",
      status: "acknowledged",
      location: "Forêt du Sud",
      lat: 48.8200,
      lon: 2.3100,
      triggeredAt: "2024-01-09T13:15:00",
      sensorId: 32,
      actionTaken: "Équipe envoyée sur place"
    },
    {
      id: 3,
      title: "Humidité Faible",
      description: "Humidité du sol à 15%, risque de sécheresse",
      type: "drought",
      level: "medium",
      status: "open",
      location: "Forêt de l'Est",
      lat: 48.8738,
      lon: 2.2950,
      triggeredAt: "2024-01-09T12:00:00",
      sensorId: 18,
      actionTaken: null
    },
    {
      id: 4,
      title: "Détection de Mouvement Anormal",
      description: "Activité humaine détectée dans zone protégée",
      type: "deforestation",
      level: "high",
      status: "resolved",
      location: "Forêt de l'Ouest",
      lat: 48.8900,
      lon: 2.3400,
      triggeredAt: "2024-01-09T10:30:00",
      sensorId: 27,
      actionTaken: "Patrouille envoyée, situation résolue"
    },
    {
      id: 5,
      title: "Batterie Faible - Capteur #12",
      description: "Niveau de batterie à 15%, maintenance requise",
      type: "sensor_failure",
      level: "warning",
      status: "open",
      location: "Forêt Centrale",
      lat: 48.8600,
      lon: 2.3300,
      triggeredAt: "2024-01-09T09:00:00",
      sensorId: 12,
      actionTaken: null
    }
  ]

  const alertTypeInfo = {
    wildfire: {
      icon: Flame,
      label: "Incendie",
      color: "from-red-500 to-orange-500"
    },
    drought: {
      icon: Droplets,
      label: "Sécheresse",
      color: "from-yellow-500 to-amber-500"
    },
    deforestation: {
      icon: Activity,
      label: "Déforestation",
      color: "from-green-500 to-emerald-500"
    },
    sensor_failure: {
      icon: Bell,
      label: "Défaillance Capteur",
      color: "from-gray-500 to-slate-500"
    }
  }

  const levelColors = {
    critical: "bg-red-500",
    high: "bg-orange-500",
    medium: "bg-yellow-500",
    warning: "bg-blue-500",
    info: "bg-green-500"
  }

  const statusColors = {
    open: "bg-red-100 text-red-700 dark:bg-red-900/30 dark:text-red-400",
    acknowledged: "bg-yellow-100 text-yellow-700 dark:bg-yellow-900/30 dark:text-yellow-400",
    resolved: "bg-green-100 text-green-700 dark:bg-green-900/30 dark:text-green-400",
    false_positive: "bg-gray-100 text-gray-700 dark:bg-gray-900/30 dark:text-gray-400"
  }

  const statusLabels = {
    open: "Ouvert",
    acknowledged: "Reconnu",
    resolved: "Résolu",
    false_positive: "Faux positif"
  }

  const filteredAlerts = filterStatus === "all"
    ? alerts
    : alerts.filter(a => a.status === filterStatus)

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
              <Bell className="mr-2 h-4 w-4" />
              Créer Alerte
            </Button>
          </nav>
        </div>
      </header>

      {/* Page Content */}
      <section className="container mx-auto px-4 py-8">
        {/* Page Header */}
        <div className="mb-8 animate-slide-up">
          <h1 className="text-4xl font-bold text-gray-900 dark:text-white mb-2">
            Alertes
          </h1>
          <p className="text-lg text-gray-600 dark:text-gray-300">
            Gestion et suivi des alertes environnementales en temps réel
          </p>
        </div>

        {/* Stats Cards */}
        <div className="grid md:grid-cols-4 gap-6 mb-8">
          <Card className="border-2 border-green-100 dark:border-green-900 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm card-hover animate-scale-in">
            <CardHeader className="pb-3">
              <CardTitle className="text-sm font-medium text-gray-600 dark:text-gray-400">
                Total Alertes
              </CardTitle>
            </CardHeader>
            <CardContent>
              <div className="text-3xl font-bold text-gray-900 dark:text-white">89</div>
              <p className="text-xs text-green-600 mt-1">+15 cette semaine</p>
            </CardContent>
          </Card>

          <Card className="border-2 border-red-200 dark:border-red-900 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm card-hover animate-scale-in" style={{ animationDelay: '0.1s' }}>
            <CardHeader className="pb-3">
              <CardTitle className="text-sm font-medium text-gray-600 dark:text-gray-400">
                Ouvertes
              </CardTitle>
            </CardHeader>
            <CardContent>
              <div className="text-3xl font-bold text-red-600">12</div>
              <p className="text-xs text-gray-500 mt-1">Action requise</p>
            </CardContent>
          </Card>

          <Card className="border-2 border-yellow-200 dark:border-yellow-900 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm card-hover animate-scale-in" style={{ animationDelay: '0.2s' }}>
            <CardHeader className="pb-3">
              <CardTitle className="text-sm font-medium text-gray-600 dark:text-gray-400">
                Reconnues
              </CardTitle>
            </CardHeader>
            <CardContent>
              <div className="text-3xl font-bold text-yellow-600">8</div>
              <p className="text-xs text-gray-500 mt-1">En cours de traitement</p>
            </CardContent>
          </Card>

          <Card className="border-2 border-green-200 dark:border-green-900 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm card-hover animate-scale-in" style={{ animationDelay: '0.3s' }}>
            <CardHeader className="pb-3">
              <CardTitle className="text-sm font-medium text-gray-600 dark:text-gray-400">
                Résolues
              </CardTitle>
            </CardHeader>
            <CardContent>
              <div className="text-3xl font-bold text-green-600">69</div>
              <p className="text-xs text-gray-500 mt-1">77.5% du total</p>
            </CardContent>
          </Card>
        </div>

        {/* Filter Tabs */}
        <div className="flex gap-2 mb-8 overflow-x-auto pb-2">
          <Button
            variant={filterStatus === "all" ? "default" : "outline"}
            onClick={() => setFilterStatus("all")}
            className={filterStatus === "all" ? "bg-green-600 hover:bg-green-700" : ""}
          >
            Toutes
          </Button>
          <Button
            variant={filterStatus === "open" ? "default" : "outline"}
            onClick={() => setFilterStatus("open")}
            className={filterStatus === "open" ? "bg-red-600 hover:bg-red-700" : ""}
          >
            <AlertTriangle className="mr-2 h-4 w-4" />
            Ouvertes
          </Button>
          <Button
            variant={filterStatus === "acknowledged" ? "default" : "outline"}
            onClick={() => setFilterStatus("acknowledged")}
            className={filterStatus === "acknowledged" ? "bg-yellow-600 hover:bg-yellow-700" : ""}
          >
            <Clock className="mr-2 h-4 w-4" />
            Reconnues
          </Button>
          <Button
            variant={filterStatus === "resolved" ? "default" : "outline"}
            onClick={() => setFilterStatus("resolved")}
            className={filterStatus === "resolved" ? "bg-green-600 hover:bg-green-700" : ""}
          >
            <CheckCircle className="mr-2 h-4 w-4" />
            Résolues
          </Button>
        </div>

        {/* Alerts List */}
        <div className="space-y-4">
          {filteredAlerts.map((alert, index) => {
            const typeInfo = alertTypeInfo[alert.type as keyof typeof alertTypeInfo]
            const Icon = typeInfo.icon

            return (
              <Card
                key={alert.id}
                className={`border-2 ${alert.level === 'critical' ? 'border-red-500 dark:border-red-500' : 'border-green-100 dark:border-green-900'} bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm card-hover animate-slide-up`}
                style={{ animationDelay: `${index * 0.1}s` }}
              >
                <CardContent className="p-6">
                  <div className="flex items-start gap-4">
                    <div className={`w-14 h-14 bg-gradient-to-br ${typeInfo.color} rounded-xl flex items-center justify-center shadow-lg flex-shrink-0`}>
                      <Icon className="h-7 w-7 text-white" />
                    </div>

                    <div className="flex-1 min-w-0">
                      <div className="flex items-start justify-between mb-2">
                        <div className="flex-1">
                          <h3 className="text-xl font-bold text-gray-900 dark:text-white mb-1">
                            {alert.title}
                          </h3>
                          <p className="text-sm text-gray-600 dark:text-gray-300 mb-2">
                            {alert.description}
                          </p>
                        </div>
                        <div className="flex items-center gap-2 ml-4">
                          <div className={`w-3 h-3 rounded-full ${levelColors[alert.level as keyof typeof levelColors]} animate-pulse`} />
                          <Badge className={statusColors[alert.status as keyof typeof statusColors]}>
                            {statusLabels[alert.status as keyof typeof statusLabels]}
                          </Badge>
                        </div>
                      </div>

                      <div className="flex flex-wrap items-center gap-4 text-sm text-gray-500 dark:text-gray-400 mb-4">
                        <span className="flex items-center gap-1">
                          <MapPin className="h-4 w-4" />
                          {alert.location}
                        </span>
                        <span className="flex items-center gap-1">
                          <Clock className="h-4 w-4" />
                          {new Date(alert.triggeredAt).toLocaleString('fr-FR')}
                        </span>
                        <span className="flex items-center gap-1">
                          <Bell className="h-4 w-4" />
                          Capteur #{alert.sensorId}
                        </span>
                      </div>

                      {alert.actionTaken && (
                        <div className="p-3 bg-green-50 dark:bg-green-900/20 rounded-lg mb-4">
                          <p className="text-sm text-green-700 dark:text-green-300">
                            <CheckCircle className="inline h-4 w-4 mr-2" />
                            Action prise: {alert.actionTaken}
                          </p>
                        </div>
                      )}

                      <div className="flex gap-2">
                        {alert.status === "open" && (
                          <>
                            <Button size="sm" className="bg-yellow-600 hover:bg-yellow-700">
                              <Clock className="mr-2 h-4 w-4" />
                              Reconnaître
                            </Button>
                            <Button size="sm" className="bg-green-600 hover:bg-green-700">
                              <CheckCircle className="mr-2 h-4 w-4" />
                              Résoudre
                            </Button>
                          </>
                        )}
                        {alert.status === "acknowledged" && (
                          <Button size="sm" className="bg-green-600 hover:bg-green-700">
                            <CheckCircle className="mr-2 h-4 w-4" />
                            Résoudre
                          </Button>
                        )}
                        <Button size="sm" variant="outline">
                          Détails
                        </Button>
                        <Button size="sm" variant="outline">
                          Historique
                        </Button>
                      </div>
                    </div>
                  </div>
                </CardContent>
              </Card>
            )
          })}
        </div>

        {/* Empty State */}
        {filteredAlerts.length === 0 && (
          <Card className="border-2 border-dashed border-gray-300 dark:border-gray-700 bg-white/50 dark:bg-gray-800/50 backdrop-blur-sm">
            <CardContent className="py-12 text-center">
              <CheckCircle className="h-16 w-16 text-gray-400 mx-auto mb-4" />
              <h3 className="text-xl font-bold text-gray-900 dark:text-white mb-2">
                Aucune alerte trouvée
              </h3>
              <p className="text-gray-600 dark:text-gray-300 mb-4">
                Aucune alerte ne correspond à ce filtre
              </p>
              <Button onClick={() => setFilterStatus("all")}>
                Voir toutes les alertes
              </Button>
            </CardContent>
          </Card>
        )}
      </section>
    </div>
  )
}
