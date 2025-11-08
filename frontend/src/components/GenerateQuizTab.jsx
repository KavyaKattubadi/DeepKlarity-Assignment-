import React, { useState } from 'react'
import { generateQuiz } from '../services/api'
import QuizDisplay from './QuizDisplay'

export default function GenerateQuizTab(){
  const [url, setUrl] = useState('')
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)
  const [error, setError] = useState(null)

  async function handleGenerate(){
    setError(null)
    setLoading(true)
    try{
      const res = await generateQuiz(url)
      setResult(res)
    }catch(err){
      setError(err?.response?.data?.detail || err.message)
    }finally{ setLoading(false) }
  }

  return (
    <div style={{maxWidth:900}}>
      <div style={{marginBottom:12}}>
        <input value={url} onChange={(e)=>setUrl(e.target.value)} style={{padding:8,width:'100%'}} placeholder="Enter Wikipedia URL" />
      </div>
      <div style={{marginBottom:12}}>
        <button onClick={handleGenerate}>{loading ? 'Generating...' : 'Generate Quiz'}</button>
      </div>
      {error && <div style={{color:'red'}}>{error}</div>}
      {result && <div style={{marginTop:16}}><QuizDisplay data={result} /></div>}
    </div>
  )
}