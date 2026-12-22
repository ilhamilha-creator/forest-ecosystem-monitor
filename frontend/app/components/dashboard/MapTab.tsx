"use client"

import { useEffect, useState } from "react"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { MapPin } from "lucide-react"
import { api } from "@/lib/api"
import dynamic from "next/dynamic"
import type { MapSensor } from "./SensorMap"

// Leaflet requires window — load client-side only
const SensorMap = dynamic(() => import("./SensorMap"), { ssr: false })

const TYPE_COLORS: Record<string, string> = {
  temperature: "#ef4444",
  humidity: "#3b82f6",
  smoke: "#f97316",
  gas: "#a855f7",
  motion: "#eab308",
  soil_moisture: "#16a34a",
  wind_speed: "#06b6d4",
  rainfall: "#2563eb",
}

export default function MapTab() {
  const [sensors, setSensors] = useState<MapSensor[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    api.get("/sensors/", { params: { limit: 200 } })
      .then((res) => setSensors(res.data.items))
      .catch(() => setSensors([]))
      .finally(() => setLoading(false))
  }, [])

  return (
    <Card>
      <CardHeader>
        <CardTitle className="flex items-center gap-2">
          <MapPin className="h-5 w-5 text-green-600" /> Carte des capteurs
        </CardTitle>
        <CardDescription>
          {sensors.length} capteur(s) — couleur selon le type de mesure (OpenStreetMap)
        </CardDescription>
      </CardHeader>
      <CardContent>
        {loading ? (
          <div className="h-[500px] flex items-center justify-center text-muted-foreground animate-pulse">
            Chargement de la carte...
          </div>
        ) : (
          <SensorMap sensors={sensors} />
        )}
        <div className="flex flex-wrap gap-3 mt-4 text-xs text-muted-foreground">
          {Object.entries(TYPE_COLORS).map(([type, color]) => (
            <span key={type} className="flex items-center gap-1">
              <span className="inline-block w-3 h-3 rounded-full" style={{ backgroundColor: color }} />
              {type}
            </span>
          ))}
        </div>
      </CardContent>
    </Card>
  )
}
