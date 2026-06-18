import { useState, useEffect } from 'react'
import { fetchSchools, SchoolItem } from '@/api/endpoints'

export function useStandards() {
  const [schools, setSchools] = useState<SchoolItem[]>([])
  const [selected, setSelected] = useState('')

  useEffect(() => {
    fetchSchools().then(res => { setSchools(res.schools); if (res.schools.length) setSelected(res.schools[0].key) })
  }, [])

  return { schools, selected, setSelected }
}
