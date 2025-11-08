import React from 'react'

export default function QuizDisplay({data}){
  if(!data) return null
  return (
    <div>
      <div style={{padding:12,border:'1px solid #ddd',borderRadius:6}}>
        <h2>{data.title}</h2>
        <p>{data.summary}</p>
      </div>
      <div style={{marginTop:12}}>
        <h3>Quiz</h3>
        <div>
          {data.quiz && data.quiz.map((q, idx)=> (
            <div key={idx} style={{padding:12,border:'1px solid #eee',marginTop:8}}>
              <div style={{fontWeight:600}}>{idx+1}. {q.question}</div>
              <ol type="A">
                {q.options.map((opt,i)=> <li key={i}>{opt}</li>)}
              </ol>
              <div style={{marginTop:6,fontSize:13,color:'#555'}}>Difficulty: {q.difficulty}</div>
              <div style={{fontSize:13,marginTop:4}}>Explanation: {q.explanation}</div>
            </div>
          ))}
        </div>
      </div>
      <div style={{marginTop:12}}>
        <h3>Related topics</h3>
        <div style={{display:'flex',gap:8,flexWrap:'wrap'}}>
          {data.related_topics && data.related_topics.map((t,i)=> <span key={i} style={{padding:'4px 8px',border:'1px solid #ddd',borderRadius:6}}>{t}</span>)}
        </div>
      </div>
    </div>
  )
}