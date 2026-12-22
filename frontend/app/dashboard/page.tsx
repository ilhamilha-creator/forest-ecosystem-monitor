"use client"

import { useState } from "react"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Leaf, AlertTriangle, Thermometer, Droplets, Wind, Activity, MessageSquare, Map } from "lucide-react"

export default function DashboardPage() {
  const [activeTab, setActiveTab] = useState("overview")

  return (
    <div className="min-h-screen bg-gray-50 dark:bg-gray-900">
      {/* Header */}
      <header className="border-b bg-white dark:bg-gray-800 sticky top-0 z-50">
        <div className="container mx-auto px-4 py-4 flex items-center justify-between">
          <div className="flex items-center gap-2">
            <Leaf className="h-8 w-8 text-green-600" />
            <h1 className="text-2xl font-bold text-gray-900 dark:text-white">
              Forest Monitor
            </h1>
          </div>
          <nav className="flex gap-4 items-center">
            <Button variant="ghost">Notifications</Button>
            <Button variant="ghost">Profil</Button>
            <Button variant="destructive">Déconnexion</Button>
          </nav>
        </div>
      </header>

      <div className="container mx-auto px-4 py-8">
        {/* Tabs */}
        <div className="flex gap-2 mb-8 overflow-x-auto">
          <Button
            variant={activeTab === "overview" ? "default" : "outline"}
            onClick={() => setActiveTab("overview")}
          >
            Vue d'ensemble
          </Button>
          <Button
            variant={activeTab === "sensors" ? "default" : "outline"}
            onClick={() => setActiveTab("sensors")}
          >
            Capteurs
          </Button>
          <Button
            variant={activeTab === "predictions" ? "default" : "outline"}
            onClick={() => setActiveTab("predictions")}
          >
            Prédictions
          </Button>
          <Button
            variant={activeTab === "alerts" ? "default" : "outline"}
            onClick={() => setActiveTab("alerts")}
          >
            Alertes
          </Button>
          <Button
            variant={activeTab === "map" ? "default" : "outline"}
            onClick={() => setActiveTab("map")}
          >
            Carte
          </Button>
          <Button
            variant={activeTab === "chatbot" ? "default" : "outline"}
            onClick={() => setActiveTab("chatbot")}
          >
            Chatbot
          </Button>
        </div>

        {/* Overview Tab */}
        {activeTab === "overview" && (
          <div className="space-y-6">
            {/* Stats Cards */}
            <div className="grid md:grid-cols-4 gap-6">
              <Card>
                <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
                  <CardTitle className="text-sm font-medium">Température Moyenne</CardTitle>
                  <Thermometer className="h-4 w-4 text-orange-500" />
                </CardHeader>
                <CardContent>
                  <div className="text-2xl font-bold">28.5°C</div>
                  <p className="text-xs text-muted-foreground">+2.3% vs hier</p>
                </CardContent>
              </Card>

              <Card>
                <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
                  <CardTitle className="text-sm font-medium">Humidité</CardTitle>
                  <Droplets className="h-4 w-4 text-blue-500" />
                </CardHeader>
                <CardContent>
                  <div className="text-2xl font-bold">65%</div>
                  <p className="text-xs text-muted-foreground">-5% vs hier</p>
                </CardContent>
              </Card>

              <Card>
                <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
                  <CardTitle className="text-sm font-medium">Vitesse Vent</CardTitle>
                  <Wind className="h-4 w-4 text-gray-500" />
                </CardHeader>
                <CardContent>
                  <div className="text-2xl font-bold">12 km/h</div>
                  <p className="text-xs text-muted-foreground">Direction: NE</p>
                </CardContent>
              </Card>

              <Card>
                <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
                  <CardTitle className="text-sm font-medium">Alertes Actives</CardTitle>
                  <AlertTriangle className="h-4 w-4 text-red-500" />
                </CardHeader>
                <CardContent>
                  <div className="text-2xl font-bold">3</div>
                  <p className="text-xs text-muted-foreground">1 critique</p>
                </CardContent>
              </Card>
            </div>

            {/* Recent Activity */}
            <Card>
              <CardHeader>
                <CardTitle>Activité Récente</CardTitle>
                <CardDescription>Dernières mises à jour des capteurs et alertes</CardDescription>
              </CardHeader>
              <CardContent>
                <div className="space-y-4">
                  <div className="flex items-center gap-4 p-4 bg-red-50 dark:bg-red-900/20 rounded-lg">
                    <AlertTriangle className="h-5 w-5 text-red-500" />
                    <div className="flex-1">
                      <p className="font-medium">Alerte Critique - Capteur #45</p>
                      <p className="text-sm text-muted-foreground">Température élevée détectée (45°C)</p>
                    </div>
                    <span className="text-sm text-muted-foreground">Il y a 5 min</span>
                  </div>

                  <div className="flex items-center gap-4 p-4 bg-yellow-50 dark:bg-yellow-900/20 rounded-lg">
                    <Activity className="h-5 w-5 text-yellow-500" />
                    <div className="flex-1">
                      <p className="font-medium">Prédiction - Risque Incendie Élevé</p>
                      <p className="text-sm text-muted-foreground">Zone Nord: probabilité 78%</p>
                    </div>
                    <span className="text-sm text-muted-foreground">Il y a 15 min</span>
                  </div>

                  <div className="flex items-center gap-4 p-4 bg-green-50 dark:bg-green-900/20 rounded-lg">
                    <Thermometer className="h-5 w-5 text-green-500" />
                    <div className="flex-1">
                      <p className="font-medium">Capteur #12 - Normal</p>
                      <p className="text-sm text-muted-foreground">Tous les paramètres dans les normes</p>
                    </div>
                    <span className="text-sm text-muted-foreground">Il y a 30 min</span>
                  </div>
                </div>
              </CardContent>
            </Card>
          </div>
        )}

        {/* Sensors Tab */}
        {activeTab === "sensors" && (
          <Card>
            <CardHeader>
              <CardTitle>Capteurs IoT</CardTitle>
              <CardDescription>Vue d'ensemble de tous les capteurs déployés</CardDescription>
            </CardHeader>
            <CardContent>
              <div className="text-center py-12 text-muted-foreground">
                <Activity className="h-12 w-12 mx-auto mb-4 opacity-50" />
                <p>Module capteurs en cours de développement...</p>
              </div>
            </CardContent>
          </Card>
        )}

        {/* Predictions Tab */}
        {activeTab === "predictions" && (
          <Card>
            <CardHeader>
              <CardTitle>Prédictions IA</CardTitle>
              <CardDescription>Modèles de Machine Learning pour prédiction des risques</CardDescription>
            </CardHeader>
            <CardContent>
              <div className="text-center py-12 text-muted-foreground">
                <Activity className="h-12 w-12 mx-auto mb-4 opacity-50" />
                <p>Module prédictions en cours de développement...</p>
              </div>
            </CardContent>
          </Card>
        )}

        {/* Alerts Tab */}
        {activeTab === "alerts" && (
          <Card>
            <CardHeader>
              <CardTitle>Alertes</CardTitle>
              <CardDescription>Historique et gestion des alertes environnementales</CardDescription>
            </CardHeader>
            <CardContent>
              <div className="text-center py-12 text-muted-foreground">
                <AlertTriangle className="h-12 w-12 mx-auto mb-4 opacity-50" />
                <p>Module alertes en cours de développement...</p>
              </div>
            </CardContent>
          </Card>
        )}

        {/* Map Tab */}
        {activeTab === "map" && (
          <Card>
            <CardHeader>
              <CardTitle>Carte Interactive</CardTitle>
              <CardDescription>Visualisation spatiale des capteurs et risques</CardDescription>
            </CardHeader>
            <CardContent>
              <div className="text-center py-12 text-muted-foreground">
                <Map className="h-12 w-12 mx-auto mb-4 opacity-50" />
                <p>Module carte en cours de développement...</p>
              </div>
            </CardContent>
          </Card>
        )}

        {/* Chatbot Tab */}
        {activeTab === "chatbot" && (
          <Card>
            <CardHeader>
              <CardTitle>Assistant IA</CardTitle>
              <CardDescription>Chatbot intelligent pour questions environnementales</CardDescription>
            </CardHeader>
            <CardContent>
              <div className="text-center py-12 text-muted-foreground">
                <MessageSquare className="h-12 w-12 mx-auto mb-4 opacity-50" />
                <p>Module chatbot en cours de développement...</p>
              </div>
            </CardContent>
          </Card>
        )}
      </div>
    </div>
  )
}
