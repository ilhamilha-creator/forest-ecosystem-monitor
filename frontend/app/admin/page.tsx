"use client"

import { useCallback, useEffect, useState } from "react"
import { useRouter } from "next/navigation"
import Link from "next/link"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Leaf, ArrowLeft, Users, Activity, AlertTriangle, Server, RefreshCw } from "lucide-react"
import { api } from "@/lib/api"
import { useAuthStore } from "@/stores/auth"

interface AdminStats {
  users: { total: number }
  sensors: { total: number; active: number }
  readings_last_24h: number
  predictions: { total: number }
  alerts: { open: number; by_level: Record<string, number> }
}

interface SystemHealth {
  status: string
  environment: string
  database: string
  redis: string
  mqtt: string
}

interface AdminUser {
  id: number
  email: string
  username: string
  full_name?: string | null
  role: string
  is_active: boolean
  is_verified: boolean
  created_at?: string
}

const ROLES = ["agent", "researcher", "admin"] as const

export default function AdminPage() {
  const [tab, setTab] = useState<"overview" | "users" | "health">("overview")
  const [stats, setStats] = useState<AdminStats | null>(null)
  const [health, setHealth] = useState<SystemHealth | null>(null)
  const [users, setUsers] = useState<AdminUser[]>([])
  const [usersTotal, setUsersTotal] = useState(0)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)
  const { user } = useAuthStore()
  const router = useRouter()

  const isAdmin = user?.role === "admin"

  const load = useCallback(async () => {
    if (!isAdmin) return
    setLoading(true)
    setError(null)
    try {
      const [dash, hlth, usr] = await Promise.allSettled([
        api.get("/admin/dashboard"),
        api.get("/admin/system/health"),
        api.get("/users/", { params: { limit: 100 } }),
      ])
      if (dash.status === "fulfilled") setStats(dash.value.data)
      if (hlth.status === "fulfilled") setHealth(hlth.value.data)
      if (usr.status === "fulfilled") {
        setUsers(usr.value.data.items)
        setUsersTotal(usr.value.data.total)
      }
      if (dash.status === "rejected") setError("Accès refusé ou erreur serveur")
    } finally {
      setLoading(false)
    }
  }, [isAdmin])

  useEffect(() => {
    if (!user) {
      router.push("/login")
      return
    }
    if (!isAdmin) {
      router.push("/dashboard")
      return
    }
    load()
  }, [user, isAdmin, router, load])

  const updateUser = async (userId: number, patch: { role?: string; is_active?: boolean }) => {
    try {
      await api.patch(`/users/${userId}`, patch)
      await load()
    } catch (err: any) {
      alert(err?.response?.data?.detail || "Erreur lors de la mise à jour")
    }
  }

  if (!isAdmin) return null

  const healthColor = (v: string) =>
    v === "connected" ? "text-green-600" : v === "disconnected" || v === "down" ? "text-red-600" : "text-yellow-600"

  return (
    <div className="min-h-screen bg-gray-50 dark:bg-gray-900">
      <header className="border-b bg-white dark:bg-gray-800 sticky top-0 z-50">
        <div className="container mx-auto px-4 py-4 flex items-center justify-between">
          <div className="flex items-center gap-3">
            <Link href="/dashboard">
              <Button variant="ghost" size="sm"><ArrowLeft className="h-4 w-4 mr-1" /> Dashboard</Button>
            </Link>
            <Leaf className="h-6 w-6 text-green-600" />
            <h1 className="text-xl font-bold text-gray-900 dark:text-white">Administration</h1>
          </div>
          <Button variant="ghost" size="sm" onClick={load} title="Actualiser">
            <RefreshCw className="h-4 w-4" />
          </Button>
        </div>
      </header>

      <div className="container mx-auto px-4 py-8">
        <div className="flex gap-2 mb-8">
          {([["overview", "Vue d'ensemble"], ["users", "Utilisateurs"], ["health", "Santé système"]] as const).map(([id, label]) => (
            <Button key={id} variant={tab === id ? "default" : "outline"} onClick={() => setTab(id)}>
              {label}
            </Button>
          ))}
        </div>

        {error && <div className="mb-6 p-4 text-sm text-red-700 bg-red-50 border border-red-200 rounded-lg">{error}</div>}

        {tab === "overview" && (
          <div className="space-y-6">
            <div className="grid md:grid-cols-4 gap-6">
              <Card>
                <CardHeader className="pb-2"><CardTitle className="text-sm flex items-center gap-2"><Users className="h-4 w-4" /> Utilisateurs</CardTitle></CardHeader>
                <CardContent><div className="text-2xl font-bold">{stats?.users.total ?? "—"}</div></CardContent>
              </Card>
              <Card>
                <CardHeader className="pb-2"><CardTitle className="text-sm flex items-center gap-2"><Activity className="h-4 w-4" /> Capteurs</CardTitle></CardHeader>
                <CardContent>
                  <div className="text-2xl font-bold">{stats?.sensors.active ?? "—"}<span className="text-sm text-muted-foreground"> / {stats?.sensors.total ?? "—"}</span></div>
                  <p className="text-xs text-muted-foreground">actifs / total</p>
                </CardContent>
              </Card>
              <Card>
                <CardHeader className="pb-2"><CardTitle className="text-sm flex items-center gap-2"><AlertTriangle className="h-4 w-4" /> Alertes ouvertes</CardTitle></CardHeader>
                <CardContent>
                  <div className="text-2xl font-bold">{stats?.alerts.open ?? "—"}</div>
                  <p className="text-xs text-muted-foreground">
                    {stats?.alerts.by_level ? Object.entries(stats.alerts.by_level).map(([k, v]) => `${v} ${k}`).join(", ") : ""}
                  </p>
                </CardContent>
              </Card>
              <Card>
                <CardHeader className="pb-2"><CardTitle className="text-sm flex items-center gap-2"><Activity className="h-4 w-4" /> Lectures 24h</CardTitle></CardHeader>
                <CardContent><div className="text-2xl font-bold">{stats?.readings_last_24h ?? "—"}</div></CardContent>
              </Card>
            </div>
            <Card>
              <CardHeader><CardTitle>Activité</CardTitle><CardDescription>Volume de données et prédictions</CardDescription></CardHeader>
              <CardContent className="grid md:grid-cols-2 gap-4">
                <div className="p-4 bg-gray-50 rounded-lg">
                  <p className="text-sm text-muted-foreground">Prédictions totales</p>
                  <p className="text-2xl font-bold">{stats?.predictions.total ?? "—"}</p>
                </div>
                <div className="p-4 bg-gray-50 rounded-lg">
                  <p className="text-sm text-muted-foreground">Environnement</p>
                  <p className="text-2xl font-bold capitalize">{health?.environment ?? "—"}</p>
                </div>
              </CardContent>
            </Card>
          </div>
        )}

        {tab === "users" && (
          <Card>
            <CardHeader>
              <CardTitle>Utilisateurs</CardTitle>
              <CardDescription>{usersTotal} compte(s)</CardDescription>
            </CardHeader>
            <CardContent>
              {loading ? (
                <p className="text-center py-8 text-muted-foreground">Chargement...</p>
              ) : (
                <div className="overflow-x-auto">
                  <table className="w-full text-sm">
                    <thead>
                      <tr className="border-b text-left text-muted-foreground">
                        <th className="py-2 pr-4">Utilisateur</th>
                        <th className="py-2 pr-4">Email</th>
                        <th className="py-2 pr-4">Rôle</th>
                        <th className="py-2 pr-4">Statut</th>
                        <th className="py-2">Actions</th>
                      </tr>
                    </thead>
                    <tbody>
                      {users.map((u) => (
                        <tr key={u.id} className="border-b last:border-0">
                          <td className="py-2 pr-4 font-medium">{u.full_name || u.username}</td>
                          <td className="py-2 pr-4">{u.email}</td>
                          <td className="py-2 pr-4">
                            <select
                              value={u.role}
                              onChange={(e) => updateUser(u.id, { role: e.target.value })}
                              disabled={u.id === user?.id}
                              className="text-xs border rounded px-2 py-1 bg-white dark:bg-gray-800"
                            >
                              {ROLES.map((r) => <option key={r} value={r}>{r}</option>)}
                            </select>
                          </td>
                          <td className="py-2 pr-4">
                            <span className={`text-xs px-2 py-1 rounded-full ${u.is_active ? "bg-green-100 text-green-700" : "bg-red-100 text-red-700"}`}>
                              {u.is_active ? "actif" : "inactif"}
                            </span>
                          </td>
                          <td className="py-2">
                            {u.id !== user?.id && (
                              <Button
                                variant="outline"
                                size="sm"
                                onClick={() => updateUser(u.id, { is_active: !u.is_active })}
                              >
                                {u.is_active ? "Désactiver" : "Activer"}
                              </Button>
                            )}
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              )}
            </CardContent>
          </Card>
        )}

        {tab === "health" && (
          <Card>
            <CardHeader>
              <CardTitle className="flex items-center gap-2"><Server className="h-5 w-5" /> Santé système</CardTitle>
              <CardDescription>État des services backend</CardDescription>
            </CardHeader>
            <CardContent>
              {health ? (
                <div className="space-y-4">
                  <div className="flex justify-between items-center p-3 border rounded-lg">
                    <span>Statut global</span>
                    <span className={`font-bold capitalize ${health.status === "healthy" ? "text-green-600" : "text-yellow-600"}`}>{health.status}</span>
                  </div>
                  {([["database", "Base de données"], ["redis", "Redis"], ["mqtt", "MQTT Broker"]] as const).map(([key, label]) => (
                    <div key={key} className="flex justify-between items-center p-3 border rounded-lg">
                      <span>{label}</span>
                      <span className={`font-medium capitalize ${healthColor(health[key as keyof SystemHealth] as string)}`}>
                        {health[key as keyof SystemHealth]}
                      </span>
                    </div>
                  ))}
                </div>
              ) : (
                <p className="text-center py-8 text-muted-foreground">Chargement...</p>
              )}
            </CardContent>
          </Card>
        )}
      </div>
    </div>
  )
}
