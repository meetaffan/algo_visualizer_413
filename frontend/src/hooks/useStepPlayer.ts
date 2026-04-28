import { useState, useEffect, useRef, useCallback } from 'react'
import type { AlgorithmResponse } from '@/types/algorithm'
import { fetchAlgorithmFrames } from '@/api/algorithmApi'
import type { AlgorithmRequest } from '@/types/algorithm'

interface UseStepPlayerOptions {
  endpoint: string
  request: AlgorithmRequest
}

export function useStepPlayer({ endpoint, request }: UseStepPlayerOptions) {
  const [data, setData] = useState<AlgorithmResponse | null>(null)
  const [currentStep, setCurrentStep] = useState(0)
  const [isPlaying, setIsPlaying] = useState(false)
  const [speed, setSpeed] = useState(600) // ms per step
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const intervalRef = useRef<ReturnType<typeof setInterval> | null>(null)

  const load = useCallback(async () => {
    setLoading(true)
    setError(null)
    setIsPlaying(false)
    setCurrentStep(0)
    try {
      const result = await fetchAlgorithmFrames(endpoint, request)
      setData(result)
    } catch (e: unknown) {
      const msg = e instanceof Error ? e.message : 'Failed to fetch algorithm data'
      setError(msg)
    } finally {
      setLoading(false)
    }
  }, [endpoint, JSON.stringify(request)])

  // auto-load when endpoint/request changes
  useEffect(() => {
    load()
  }, [load])

  // auto-play interval
  useEffect(() => {
    if (isPlaying && data) {
      intervalRef.current = setInterval(() => {
        setCurrentStep((s) => {
          if (s >= data.total_steps - 1) {
            setIsPlaying(false)
            return s
          }
          return s + 1
        })
      }, speed)
    } else {
      if (intervalRef.current) clearInterval(intervalRef.current)
    }
    return () => {
      if (intervalRef.current) clearInterval(intervalRef.current)
    }
  }, [isPlaying, speed, data])

  const play = () => {
    if (data && currentStep >= data.total_steps - 1) setCurrentStep(0)
    setIsPlaying(true)
  }
  const pause = () => setIsPlaying(false)
  const next = () => {
    if (data) setCurrentStep((s) => Math.min(s + 1, data.total_steps - 1))
  }
  const prev = () => setCurrentStep((s) => Math.max(s - 1, 0))
  const reset = () => {
    setIsPlaying(false)
    setCurrentStep(0)
  }

  const currentFrame = data?.frames[currentStep] ?? null

  return {
    data,
    currentStep,
    currentFrame,
    isPlaying,
    speed,
    setSpeed,
    loading,
    error,
    play,
    pause,
    next,
    prev,
    reset,
    reload: load,
  }
}
