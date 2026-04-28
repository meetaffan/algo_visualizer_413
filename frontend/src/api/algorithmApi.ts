import axios from 'axios'
import type { AlgorithmRequest, AlgorithmResponse } from '@/types/algorithm'

const api = axios.create({
  baseURL: 'http://localhost:8000',
  headers: { 'Content-Type': 'application/json' },
})

export async function fetchAlgorithmFrames(
  endpoint: string,
  req: AlgorithmRequest,
): Promise<AlgorithmResponse> {
  const { data } = await api.post<AlgorithmResponse>(endpoint, req)
  return data
}
