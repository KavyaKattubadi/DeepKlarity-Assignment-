import React from 'react'
export default function Modal({children, onClose}){
  return (
    <div style={{position:'fixed',inset:0,background:'rgba(0,0,0,0.3)',display:'flex',alignItems:'center',justifyContent:'center',padding:12}}>
      <div style={{background:'#fff',borderRadius:8,maxWidth:900,width:'100%',padding:12,position:'relative'}}>
        <button onClick={onClose} style={{position:'absolute',right:8,top:8}}>Close</button>
        {children}
      </div>
    </div>
  )
}