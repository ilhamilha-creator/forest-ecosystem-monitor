"use client"

import { useCallback, useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import Link from "next/link"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Leaf, AlertTriangle, Activity, LogOut, RefreshCw } from "lucide-react"
import { api } from "@/lib/api"
import { useAuthStore } from "@/stores/auth"
import { useSensorUpdates } from "@/hooks/useSensorUpdates"
import PredictionsTab from "@/app/components/dashboard/PredictionsTab"
import ChatbotTab from "@/app/components/dashboard/ChatbotTab"

interface Sensor {
  id: number
  name: string
  sensor_type: string
  device_id: string
  location_name?: string | null
  is_active: boolean
  battery_level: number
  last_seen?: string | null
}

interface Alert {
  id: number
  title: string
  alert_type: string
  level: string
  status: string
  location_name?: string | null
  triggered_at?: string | null
}

interface DashboardStats {
  sensors?: { total: number; active: number }
  readings_last_24h?: number
  alerts?: { open: number; acknowledged?: number; by_level: Record<string, number> }
}

const LEVEL_COLORS: Record<string, string> = {
  info: "bg-blue-50 text-blue-700",
  warning: "bg-yellow-50 text-yellow-700",
  critical: "bg-red-50 text-red-700",
  emergency: "bg-red-100 text-red-900",
}

export default function DashboardPage() {
  const [activeTab, setActiveTab] = useState("overview")
  const [sensors, setSensors] = useState<Sensor[]>([])
  const [alerts, setAlerts] = useState<Alert[]>([])
  const [stats, setStats] = useState<DashboardStats | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)
  const { user, logout } = useAuthStore()
  const router = useRouter()
  const { connected: wsConnected } = useSensorUpdates(
    (event) => {
      if (event.type === "alert" || event.type === "prediction") load()
    },
    !!user
  )

  const load = useCallback(async () => {
    setLoading(true)
    setError(null)
    try {
      const [sensorsRes, alertsRes, dashRes] = await Promise.allSettled([
        api.get("/sensors/", { params: { limit: 50 } }),
        api.get("/alerts/", { params: { limit: 10 } }),
        api.get("/stats/overview"),
      ])
      if (sensorsRes.status === "fulfilled") setSensors(sensorsRes.value.data.items)
      if (alertsRes.status === "fulfilled") setAlerts(alertsRes.value.data.items)
      if (dashRes.status === "fulfilled") setStats(dashRes.value.data)
      if (sensorsRes.status === "rejected" && alertsRes.status === "rejected") {
        setError("Impossible de charger les données")
      }
    } catch {
      setError("Erreur de connexion au serveur")
    } finally {
      setLoading(false)
    }
  }, [])

  useEffect(() => {
    if (!user) {
      router.push("/login")
      return
    }
    load()
  }, [user, router, load])

  const handleLogout = () => {
    logout()
    router.push("/login")
  }

  const activeAlerts = alerts.filter((a) => a.status === "open" || a.status === "acknowledged")
  const openCount = stats?.alerts?.open ?? activeAlerts.length

  const tabs = [
    ["overview", "Vue d'ensemble"],
    ["sensors", "Capteurs"],
    ["predictions", "Prédictions"],
    ["alerts", "Alertes"],
    ["map", "Carte"],
    ["chatbot", "Chatbot"],
  ] as const

  return (
    <div className="min-h-screen bg-gray-50 dark:bg-gray-900">
      <header className="border-b bg-white dark:bg-gray-800 sticky top-0 z-50">
        <div className="container mx-auto px-4 py-4 flex items-center justify-between">
          <div className="flex items-center gap-2">
            <Leaf className="h-8 w-8 text-green-600" />
            <h1 className="text-2xl font-bold text-gray-900 dark:text-white">Forest Monitor</h1>
          </div>
          <nav className="flex gap-4 items-center">
            {user?.role === "admin" && (
              <Link href="/admin" className="text-sm text-green-600 hover:underline font-medium">
                Administration
              </Link>
            )}
            <span className="text-sm text-gray-600 dark:text-gray-300">
              {user?.full_name || user?.username} <span className="text-xs text-gray-400">({user?.role})</span>
            </span>
            <Button variant="ghost" size="sm" onClick={load} title="Actualiser">
              <RefreshCw className="h-4 w-4" />
            </Button>
            <span
              className={`text-xs px-2 py-1 rounded-full ${wsConnected ? "bg-green-100 text-green-700" : "bg-gray-200 text-gray-500"}`}
              title="Flux temps réel"
            >
              {wsConnected ? "Live" : "Hors ligne"}
            </span>
            <Button variant="destructive" size="sm" onClick={handleLogout}>
              <LogOut className="h-4 w-4 mr-1" /> Déconnexion
            </Button>
          </nav>
        </div>
      </header>

      <div className="container mx-auto px-4 py-8">
        <div className="flex gap-2 mb-8 overflow-x-auto">
          {tabs.map(([id, label]) => (
            <Button
              key={id}
              variant={activeTab === id ? "default" : "outline"}
              onClick={() => setActiveTab(id)}
            >
              {label}
            </Button>
          ))}
        </div>

        {error && (
          <div className="mb-6 p-4 text-sm text-red-700 bg-red-50 border border-red-200 rounded-lg">
            {error}
          </div>
        )}

        {loading ? (
          <div className="grid md:grid-cols-4 gap-6">
            {[...Array(4)].map((_, i) => (
              <Card key={i} className="animate-pulse">
                <CardHeader className="pb-2"><div className="h-4 bg-gray-200 rounded w-2/3" /></CardHeader>
                <CardContent><div className="h-8 bg-gray-200 rounded w-1/2" /></CardContent>
              </Card>
            ))}
          </div>
        ) : activeTab === "overview" ? (
          <div className="space-y-6">
            <div className="grid md:grid-cols-4 gap-6">
              <Card>
                <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
                  <CardTitle className="text-sm font-medium">Capteurs Actifs</CardTitle>
                  <Activity className="h-4 w-4 text-green-500" />
                </CardHeader>
                <CardContent>
                  <div className="text-2xl font-bold">{stats?.sensors?.active ?? sensors.filter(s => s.is_active).length}</div>
                  <p className="text-xs text-muted-foreground">{stats?.sensors?.total ?? sensors.length} au total</p>
                </CardContent>
              </Card>
              <Card>
                <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
                  <CardTitle className="text-sm font-medium">Alertes Ouvertes</CardTitle>
                  <AlertTriangle className="h-4 w-4 text-red-500" />
                </CardHeader>
                <CardContent>
                  <div className="text-2xl font-bold">{openCount}</div>
                  <p className="text-xs text-muted-foreground">
                    {stats?.alerts?.by_level ? Object.entries(stats.alerts.by_level).map(([k, v]) => `${v} ${k}`).join(", ") || "aucune" : "par niveau"}
                  </p>
                </CardContent>
              </Card>
              <Card>
                <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
                  <CardTitle className="text-sm font-medium">Lectures 24h</CardTitle>
                  <Activity className="h-4 w-4 text-blue-500" />
                </CardHeader>
                <CardContent>
                  <div className="text-2xl font-bold">{stats?.readings_last_24h ?? "—"}</div>
                  <p className="text-xs text-muted-foreground">points de mesure</p>
                </CardContent>
              </Card>
              <Card>
                <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
                  <CardTitle className="text-sm font-medium">Alertes acquittées</CardTitle>
                  <Leaf className="h-4 w-4 text-emerald-500" />
                </CardHeader>
                <CardContent>
                  <div className="text-2xl font-bold">{stats?.alerts?.acknowledged ?? "—"}</div>
                  <p className="text-xs text-muted-foreground">traitées par les agents</p>
                </CardContent>
              </Card>
            </div>

            <Card>
              <CardHeader>
                <CardTitle>Alertes récentes</CardTitle>
                <CardDescription>Dernières alertes environnementales</CardDescription>
              </CardHeader>
              <CardContent>
                {alerts.length === 0 ? (
                  <p className="text-center py-8 text-muted-foreground">Aucune alerte pour le moment</p>
                ) : (
                  <div className="space-y-3">
                    {alerts.slice(0, 5).map((a) => (
                      <div key={a.id} className="flex items-center gap-4 p-3 rounded-lg border">
                        <AlertTriangle className="h-5 w-5 text-amber-500 shrink-0" />
                        <div className="flex-1 min-w-0">
                          <p className="font-medium truncate">{a.title}</p>
                          <p className="text-sm text-muted-foreground">
                            {a.location_name || "—"} · {new Date(a.triggered_at || "").toLocaleString("fr-FR")}
                          </p>
                        </div>
                        <span className={`text-xs px-2 py-1 rounded-full ${LEVEL_COLORS[a.level] || "bg-gray-100"}`}>
                          {a.level}
                        </span>
                      </div>
                    ))}
                  </div>
                )}
              </CardContent>
            </Card>
          </div>
        ) : activeTab === "sensors" ? (
          <Card>
            <CardHeader>
              <CardTitle>Capteurs IoT</CardTitle>
              <CardDescription>{sensors.length} capteur(s) enregistré(s)</CardDescription>
            </CardHeader>
            <CardContent>
              {sensors.length === 0 ? (
                <p className="text-center py-12 text-muted-foreground">Aucun capteur</p>
              ) : (
                <div className="overflow-x-auto">
                  <table className="w-full text-sm">
                    <thead>
                      <tr className="border-b text-left text-muted-foreground">
                        <th className="py-2 pr-4">Nom</th>
                        <th className="py-2 pr-4">Type</th>
                        <th className="py-2 pr-4">Device ID</th>
                        <th className="py-2 pr-4">Localisation</th>
                        <th className="py-2 pr-4">Batterie</th>
                        <th className="py-2">Statut</th>
                      </tr>
                    </thead>
                    <tbody>
                      {sensors.map((s) => (
                        <tr key={s.id} className="border-b last:border-0">
                          <td className="py-2 pr-4 font-medium">{s.name}</td>
                          <td className="py-2 pr-4">{s.sensor_type}</td>
                          <td className="py-2 pr-4 font-mono text-xs">{s.device_id}</td>
                          <td className="py-2 pr-4">{s.location_name || "—"}</td>
                          <td className="py-2 pr-4">{Math.round(s.battery_level)}%</td>
                          <td className="py-2">
                            <span className={`text-xs px-2 py-1 rounded-full ${s.is_active ? "bg-green-100 text-green-700" : "bg-gray-200 text-gray-600"}`}>
                              {s.is_active ? "actif" : "inactif"}
                            </span>
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              )}
            </CardContent>
          </Card>
        ) : activeTab === "alerts" ? (
          <Card>
            <CardHeader>
              <CardTitle>Alertes</CardTitle>
              <CardDescription>{alerts.length} alerte(s) récente(s)</CardDescription>
            </CardHeader>
            <CardContent>
              {alerts.length === 0 ? (
                <p className="text-center py-12 text-muted-foreground">Aucune alerte</p>
              ) : (
                <div className="space-y-3">
                  {alerts.map((a) => (
                    <div key={a.id} className="flex items-center gap-4 p-3 rounded-lg border">
                      <AlertTriangle className="h-5 w-5 text-amber-500 shrink-0" />
                      <div className="flex-1 min-w-0">
                        <p className="font-medium truncate">{a.title}</p>
                        <p className="text-sm text-muted-foreground">
                          {a.alert_type} · {a.location_name || "—"} · {new Date(a.triggered_at || "").toLocaleString("fr-FR")}
                        </p>
                      </div>
                      <span className={`text-xs px-2 py-1 rounded-full ${LEVEL_COLORS[a.level] || "bg-gray-100"}`}>{a.level}</span>
                      <span className="text-xs px-2 py-1 rounded-full bg-gray-100">{a.status}</span>
                    </div>
                  ))}
                </div>
              )}
            </CardContent>
          </Card>
        ) : activeTab === "predictions" ? (
          <PredictionsTab />
        ) : activeTab === "chatbot" ? (
          <ChatbotTab />
        ) : activeTab === "map" ? (
          <Card>
            <CardHeader>
              <CardTitle>Carte des capteurs</CardTitle>
              <CardDescription>Visualisation géographique — nécessite Mapbox (Phase E-suite)</CardDescription>
            </CardHeader>
            <CardContent>
              <div className="text-center py-12 text-muted-foreground">
                <Activity className="h-12 w-12 mx-auto mb-4 opacity-50" />
                <p>La carte interactive arrive prochainement.</p>
              </div>
            </CardContent>
          </Card>
        ) : null}
      </div>
    </div>
  )
}
