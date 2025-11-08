import React, { useState } from 'react'
import GenerateQuizTab from './components/GenerateQuizTab'
import HistoryTab from './components/HistoryTab'

export default function App(){
  const [tab, setTab] = useState('generate')
  return (
    <div>
      <nav style={{padding:12, borderBottom:'1px solid #ddd'}}>
        <button onClick={()=>setTab('generate')}>Generate Quiz</button>
        <button onClick={()=>setTab('history')} style={{marginLeft:8}}>History</button>
      </nav>
      <main style={{padding:16}}>
        {tab==='generate' ? <GenerateQuizTab /> : <HistoryTab />}
      </main>
    </div>
  )
}