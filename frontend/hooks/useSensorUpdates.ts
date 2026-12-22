"use client"

import { useEffect, useRef, useState } from "react"

export interface WsEvent {
  type: "sensor_reading" | "alert" | "prediction" | "pong" | string
  data: Record<string, unknown>
}

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000"
const WS_URL = API_URL.replace(/^http/, "ws")

/**
 * Connect to the authenticated WebSocket feed.
 * Calls onEvent for every server message; auto-reconnects with backoff.
 */
export function useSensorUpdates(onEvent?: (event: WsEvent) => void, enabled = true) {
  const [connected, setConnected] = useState(false)
  const onEventRef = useRef(onEvent)
  onEventRef.current = onEvent

  useEffect(() => {
    if (!enabled || typeof window === "undefined") return

    const token = localStorage.getItem("access_token")
    if (!token) return

    let ws: WebSocket | null = null
    let retry: ReturnType<typeof setTimeout> | null = null
    let attempts = 0
    let closed = false

    const connect = () => {
      ws = new WebSocket(`${WS_URL}/api/v1/ws/sensor-updates?token=${encodeURIComponent(token)}`)

      ws.onopen = () => {
        setConnected(true)
        attempts = 0
      }
      ws.onmessage = (e) => {
        try {
          onEventRef.current?.(JSON.parse(e.data) as WsEvent)
        } catch {
          // ignore malformed frames
        }
      }
      ws.onclose = () => {
        setConnected(false)
        if (closed) return
        attempts += 1
        retry = setTimeout(connect, Math.min(1000 * 2 ** attempts, 15000))
      }
      ws.onerror = () => ws?.close()
    }

    connect()
    return () => {
      closed = true
      if (retry) clearTimeout(retry)
      ws?.close()
    }
  }, [enabled])

  return { connected }
}
