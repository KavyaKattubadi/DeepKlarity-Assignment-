import React, { useEffect, useState } from 'react'
import { fetchHistory, fetchQuizById } from '../services/api'
import Modal from './Modal'
import QuizDisplay from './QuizDisplay'

export default function HistoryTab(){
  const [items, setItems] = useState([])
  const [selected, setSelected] = useState(null)
  const [showModal, setShowModal] = useState(false)

  useEffect(()=>{ load() }, [])
  async function load(){
    const res = await fetchHistory()
    setItems(res)
  }

  async function openDetails(id){
    const data = await fetchQuizById(id)
    setSelected(data)
    setShowModal(true)
  }

  return (
    <div style={{maxWidth:1000}}>
      <table style={{width:'100%', borderCollapse:'collapse'}}>
        <thead><tr><th>ID</th><th>Title</th><th>URL</th><th>Date</th><th>Action</th></tr></thead>
        <tbody>
          {items.map(i=> (
            <tr key={i.id} style={{borderTop:'1px solid #eee'}}>
              <td>{i.id}</td>
              <td>{i.title}</td>
              <td style={{maxWidth:300, overflow:'hidden', textOverflow:'ellipsis', whiteSpace:'nowrap'}}>{i.url}</td>
              <td>{new Date(i.date_generated).toLocaleString()}</td>
              <td><button onClick={()=>openDetails(i.id)}>Details</button></td>
            </tr>
          ))}
        </tbody>
      </table>
      {showModal && (
        <Modal onClose={()=>setShowModal(false)}>
          <QuizDisplay data={selected} />
        </Modal>
      )}
    </div>
  )
}