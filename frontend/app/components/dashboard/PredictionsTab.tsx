"use client"

import { useCallback, useEffect, useState } from "react"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Badge } from "@/components/ui/badge"
import { TrendingUp, RefreshCw, Sparkles } from "lucide-react"
import { api } from "@/lib/api"

interface Prediction {
  id: number
  disaster_type: string
  probability: number
  severity?: string | null
  confidence?: number | null
  model_name?: string | null
  location_name?: string | null
  recommendation?: string | null
  status: string
  created_at: string
}

const SEVERITY_COLORS: Record<string, string> = {
  low: "bg-green-100 text-green-700",
  medium: "bg-yellow-100 text-yellow-700",
  high: "bg-orange-100 text-orange-700",
  critical: "bg-red-100 text-red-700",
}

const DISASTER_LABELS: Record<string, string> = {
  wildfire: "Incendie",
  drought: "Sécheresse",
  deforestation: "Déforestation",
  flood: "Inondation",
  storm: "Tempête",
  pest_outbreak: "Peste",
}

export default function PredictionsTab() {
  const [predictions, setPredictions] = useState<Prediction[]>([])
  const [loading, setLoading] = useState(true)
  const [running, setRunning] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const load = useCallback(async () => {
    setLoading(true)
    try {
      const res = await api.get("/predictions/", { params: { limit: 50 } })
      setPredictions(res.data.items)
    } catch {
      setError("Impossible de charger les prédictions")
    } finally {
      setLoading(false)
    }
  }, [])

  useEffect(() => {
    load()
  }, [load])

  const runAnalysis = async () => {
    setRunning(true)
    setError(null)
    try {
      // Analyze the forest center by default; sensors refine the signal
      await api.post("/predictions/predict", {
        location_lat: 0,
        location_lon: 0,
        radius: 5000,
      })
      await load()
    } catch {
      setError("Échec de l'analyse prédictive")
    } finally {
      setRunning(false)
    }
  }

  if (loading) {
    return (
      <Card>
        <CardContent className="py-12 text-center text-muted-foreground animate-pulse">
          Chargement des prédictions...
        </CardContent>
      </Card>
    )
  }

  return (
    <div className="space-y-6">
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <TrendingUp className="h-5 w-5 text-blue-500" />
            Prédictions de risques
          </CardTitle>
          <CardDescription>
            Moteur d'analyse basé sur les dernières lectures des capteurs (règles v1 — ML à venir)
          </CardDescription>
        </CardHeader>
        <CardContent className="flex gap-3">
          <Button onClick={runAnalysis} disabled={running}>
            <Sparkles className="h-4 w-4 mr-1" />
            {running ? "Analyse en cours..." : "Lancer une analyse"}
          </Button>
          <Button variant="outline" onClick={load}>
            <RefreshCw className="h-4 w-4 mr-1" /> Actualiser
          </Button>
        </CardContent>
      </Card>

      {error && (
        <div className="p-4 text-sm text-red-700 bg-red-50 border border-red-200 rounded-lg">{error}</div>
      )}

      {predictions.length === 0 ? (
        <Card>
          <CardContent className="py-12 text-center text-muted-foreground">
            Aucune prédiction. Lancez une analyse pour évaluer les risques actuels.
          </CardContent>
        </Card>
      ) : (
        <div className="grid md:grid-cols-2 gap-4">
          {predictions.map((p) => (
            <Card key={p.id}>
              <CardHeader className="pb-2">
                <div className="flex items-center justify-between">
                  <CardTitle className="text-base">
                    {DISASTER_LABELS[p.disaster_type] || p.disaster_type}
                  </CardTitle>
                  <div className="flex gap-2">
                    <Badge className={SEVERITY_COLORS[p.severity || "low"] || ""}>
                      {p.severity || "low"}
                    </Badge>
                    <Badge variant="outline">{Math.round((p.probability || 0) * 100)}%</Badge>
                  </div>
                </div>
                <CardDescription>
                  {p.model_name} · {new Date(p.created_at).toLocaleString("fr-FR")}
                </CardDescription>
              </CardHeader>
              <CardContent>
                <p className="text-sm text-muted-foreground">{p.recommendation}</p>
              </CardContent>
            </Card>
          ))}
        </div>
      )}
    </div>
  )
}
