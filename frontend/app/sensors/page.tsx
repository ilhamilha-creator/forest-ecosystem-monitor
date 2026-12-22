"use client"

import { useState } from "react"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Badge } from "@/components/ui/badge"
import { Leaf, Thermometer, Droplets, Wind, Flame, Activity, Plus, Filter, Search, MapPin, Battery, Signal } from "lucide-react"
import Link from "next/link"

export default function SensorsPage() {
  const [searchQuery, setSearchQuery] = useState("")
  const [filterType, setFilterType] = useState("all")

  const sensors = [
    {
      id: 1,
      name: "Sensor Alpha-001",
      type: "temperature",
      location: "Forêt du Nord",
      lat: 48.8566,
      lon: 2.3522,
      status: "active",
      battery: 85,
      lastSeen: "2 min ago",
      value: 28.5,
      unit: "°C"
    },
    {
      id: 2,
      name: "Sensor Beta-002",
      type: "humidity",
      location: "Forêt de l'Est",
      lat: 48.8738,
      lon: 2.2950,
      status: "active",
      battery: 92,
      lastSeen: "1 min ago",
      value: 65,
      unit: "%"
    },
    {
      id: 3,
      name: "Sensor Gamma-003",
      type: "smoke",
      location: "Forêt du Sud",
      lat: 48.8200,
      lon: 2.3100,
      status: "warning",
      battery: 45,
      lastSeen: "5 min ago",
      value: 350,
      unit: "PPM"
    },
    {
      id: 4,
      name: "Sensor Delta-004",
      type: "wind",
      location: "Forêt de l'Ouest",
      lat: 48.8900,
      lon: 2.3400,
      status: "active",
      battery: 78,
      lastSeen: "3 min ago",
      value: 12,
      unit: "km/h"
    },
    {
      id: 5,
      name: "Sensor Epsilon-005",
      type: "temperature",
      location: "Forêt Centrale",
      lat: 48.8600,
      lon: 2.3300,
      status: "inactive",
      battery: 15,
      lastSeen: "2 hours ago",
      value: 0,
      unit: "°C"
    },
    {
      id: 6,
      name: "Sensor Zeta-006",
      type: "soil_moisture",
      location: "Forêt Rhénane",
      lat: 48.8400,
      lon: 2.3200,
      status: "active",
      battery: 95,
      lastSeen: "1 min ago",
      value: 42,
      unit: "%"
    }
  ]

  const sensorIcons = {
    temperature: Thermometer,
    humidity: Droplets,
    smoke: Flame,
    wind: Wind,
    soil_moisture: Droplets,
    motion: Activity
  }

  const sensorColors = {
    temperature: "from-orange-500 to-red-500",
    humidity: "from-blue-500 to-cyan-500",
    smoke: "from-red-500 to-orange-500",
    wind: "from-gray-500 to-slate-500",
    soil_moisture: "from-green-500 to-emerald-500",
    motion: "from-purple-500 to-pink-500"
  }

  const statusColors = {
    active: "bg-green-500",
    warning: "bg-yellow-500",
    inactive: "bg-red-500"
  }

  const filteredSensors = sensors.filter(sensor => {
    const matchesSearch = sensor.name.toLowerCase().includes(searchQuery.toLowerCase()) ||
                         sensor.location.toLowerCase().includes(searchQuery.toLowerCase())
    const matchesFilter = filterType === "all" || sensor.type === filterType
    return matchesSearch && matchesFilter
  })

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
              <Plus className="mr-2 h-4 w-4" />
              Ajouter Capteur
            </Button>
          </nav>
        </div>
      </header>

      {/* Page Content */}
      <section className="container mx-auto px-4 py-8">
        {/* Page Header */}
        <div className="mb-8 animate-slide-up">
          <h1 className="text-4xl font-bold text-gray-900 dark:text-white mb-2">
            Capteurs IoT
          </h1>
          <p className="text-lg text-gray-600 dark:text-gray-300">
            Gérez et surveillez tous vos capteurs en temps réel
          </p>
        </div>

        {/* Stats Cards */}
        <div className="grid md:grid-cols-4 gap-6 mb-8">
          <Card className="border-2 border-green-100 dark:border-green-900 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm card-hover animate-scale-in">
            <CardHeader className="pb-3">
              <CardTitle className="text-sm font-medium text-gray-600 dark:text-gray-400">
                Total Capteurs
              </CardTitle>
            </CardHeader>
            <CardContent>
              <div className="text-3xl font-bold text-gray-900 dark:text-white">524</div>
              <p className="text-xs text-green-600 mt-1">+12 cette semaine</p>
            </CardContent>
          </Card>

          <Card className="border-2 border-green-100 dark:border-green-900 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm card-hover animate-scale-in" style={{ animationDelay: '0.1s' }}>
            <CardHeader className="pb-3">
              <CardTitle className="text-sm font-medium text-gray-600 dark:text-gray-400">
                Actifs
              </CardTitle>
            </CardHeader>
            <CardContent>
              <div className="text-3xl font-bold text-green-600">489</div>
              <p className="text-xs text-gray-500 mt-1">93.3% du total</p>
            </CardContent>
          </Card>

          <Card className="border-2 border-green-100 dark:border-green-900 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm card-hover animate-scale-in" style={{ animationDelay: '0.2s' }}>
            <CardHeader className="pb-3">
              <CardTitle className="text-sm font-medium text-gray-600 dark:text-gray-400">
                Avertissements
              </CardTitle>
            </CardHeader>
            <CardContent>
              <div className="text-3xl font-bold text-yellow-600">23</div>
              <p className="text-xs text-gray-500 mt-1">Besoin d'attention</p>
            </CardContent>
          </Card>

          <Card className="border-2 border-green-100 dark:border-green-900 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm card-hover animate-scale-in" style={{ animationDelay: '0.3s' }}>
            <CardHeader className="pb-3">
              <CardTitle className="text-sm font-medium text-gray-600 dark:text-gray-400">
                Inactifs
              </CardTitle>
            </CardHeader>
            <CardContent>
              <div className="text-3xl font-bold text-red-600">12</div>
              <p className="text-xs text-gray-500 mt-1">Maintenance requise</p>
            </CardContent>
          </Card>
        </div>

        {/* Filters */}
        <div className="flex flex-col md:flex-row gap-4 mb-8">
          <div className="relative flex-1">
            <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 h-5 w-5 text-gray-400" />
            <input
              type="text"
              placeholder="Rechercher un capteur..."
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              className="w-full pl-10 pr-4 py-3 border-2 border-gray-200 dark:border-gray-700 rounded-xl focus:outline-none focus:border-green-500 dark:focus:border-green-500 bg-white dark:bg-gray-900 text-gray-900 dark:text-white transition-all"
            />
          </div>

          <div className="flex gap-2">
            <Button
              variant={filterType === "all" ? "default" : "outline"}
              onClick={() => setFilterType("all")}
              className={filterType === "all" ? "bg-green-600 hover:bg-green-700" : ""}
            >
              Tous
            </Button>
            <Button
              variant={filterType === "temperature" ? "default" : "outline"}
              onClick={() => setFilterType("temperature")}
              className={filterType === "temperature" ? "bg-orange-500 hover:bg-orange-600" : ""}
            >
              <Thermometer className="mr-2 h-4 w-4" />
              Température
            </Button>
            <Button
              variant={filterType === "humidity" ? "default" : "outline"}
              onClick={() => setFilterType("humidity")}
              className={filterType === "humidity" ? "bg-blue-500 hover:bg-blue-600" : ""}
            >
              <Droplets className="mr-2 h-4 w-4" />
              Humidité
            </Button>
            <Button
              variant={filterType === "smoke" ? "default" : "outline"}
              onClick={() => setFilterType("smoke")}
              className={filterType === "smoke" ? "bg-red-500 hover:bg-red-600" : ""}
            >
              <Flame className="mr-2 h-4 w-4" />
              Fumée
            </Button>
          </div>
        </div>

        {/* Sensors Grid */}
        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
          {filteredSensors.map((sensor, index) => {
            const Icon = sensorIcons[sensor.type as keyof typeof sensorIcons] || Activity
            const colorClass = sensorColors[sensor.type as keyof typeof sensorColors] || "from-gray-500 to-slate-500"

            return (
              <Card
                key={sensor.id}
                className="border-2 border-green-100 dark:border-green-900 bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm card-hover animate-scale-in"
                style={{ animationDelay: `${index * 0.05}s` }}
              >
                <CardHeader>
                  <div className="flex items-start justify-between mb-4">
                    <div className={`w-14 h-14 bg-gradient-to-br ${colorClass} rounded-xl flex items-center justify-center shadow-lg`}>
                      <Icon className="h-7 w-7 text-white" />
                    </div>
                    <div className="flex items-center gap-2">
                      <div className={`w-3 h-3 rounded-full ${statusColors[sensor.status as keyof typeof statusColors]} animate-pulse`} />
                      <Badge variant={sensor.status === "active" ? "default" : "destructive"}>
                        {sensor.status}
                      </Badge>
                    </div>
                  </div>
                  <CardTitle className="text-xl">{sensor.name}</CardTitle>
                  <CardDescription className="flex items-center gap-1">
                    <MapPin className="h-4 w-4" />
                    {sensor.location}
                  </CardDescription>
                </CardHeader>
                <CardContent>
                  <div className="space-y-4">
                    <div className="flex items-center justify-between">
                      <span className="text-sm text-gray-600 dark:text-gray-400">Valeur actuelle</span>
                      <span className="text-2xl font-bold text-gray-900 dark:text-white">
                        {sensor.value} <span className="text-sm font-normal text-gray-500">{sensor.unit}</span>
                      </span>
                    </div>

                    <div className="grid grid-cols-2 gap-4">
                      <div className="flex items-center gap-2">
                        <Battery className="h-4 w-4 text-gray-500" />
                        <div>
                          <p className="text-xs text-gray-500">Batterie</p>
                          <p className="text-sm font-medium text-gray-900 dark:text-white">{sensor.battery}%</p>
                        </div>
                      </div>
                      <div className="flex items-center gap-2">
                        <Signal className="h-4 w-4 text-gray-500" />
                        <div>
                          <p className="text-xs text-gray-500">Signal</p>
                          <p className="text-sm font-medium text-gray-900 dark:text-white">Excellent</p>
                        </div>
                      </div>
                    </div>

                    <div className="pt-4 border-t">
                      <p className="text-xs text-gray-500">Dernière activité</p>
                      <p className="text-sm text-gray-900 dark:text-white">{sensor.lastSeen}</p>
                    </div>

                    <div className="flex gap-2">
                      <Button variant="outline" className="flex-1">
                        Détails
                      </Button>
                      <Button variant="outline" className="flex-1">
                        Historique
                      </Button>
                    </div>
                  </div>
                </CardContent>
              </Card>
            )
          })}
        </div>

        {/* Empty State */}
        {filteredSensors.length === 0 && (
          <Card className="border-2 border-dashed border-gray-300 dark:border-gray-700 bg-white/50 dark:bg-gray-800/50 backdrop-blur-sm">
            <CardContent className="py-12 text-center">
              <Activity className="h-16 w-16 text-gray-400 mx-auto mb-4" />
              <h3 className="text-xl font-bold text-gray-900 dark:text-white mb-2">
                Aucun capteur trouvé
              </h3>
              <p className="text-gray-600 dark:text-gray-300 mb-4">
                Essayez de modifier vos critères de recherche
              </p>
              <Button onClick={() => { setSearchQuery(""); setFilterType("all") }}>
                Réinitialiser les filtres
              </Button>
            </CardContent>
          </Card>
        )}
      </section>
    </div>
  )
}
