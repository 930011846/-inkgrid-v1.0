import { useState, useEffect } from 'react'
import { fetchSchools, SchoolItem } from '@/api/endpoints'

export function useStandards() {
  const [schools, setSchools] = useState<SchoolItem[]>([])
  const [selected, setSelected] = useState('')
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    fetchSchools()
      .then(res => {
        setSchools(res.schools)
        if (res.schools.length) setSelected(res.schools[0].key)
      })
      .catch(() => setError('无法获取学校列表，请检查网络连接'))
      .finally(() => setLoading(false))
  }, [])

  return { schools, selected, setSelected, loading, error }
}
