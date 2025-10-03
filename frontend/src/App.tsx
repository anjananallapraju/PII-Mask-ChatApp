import React from "react"
import Chat from "./components/Chat"

function App() {
  return (
    // Background ni Light Off-White ki maarusthu, main container width ni pencham
    <div className="h-screen flex items-center justify-center" style={{backgroundColor: '#F2F0EB'}}>
      {/* Container width max-w-3xl nundi max-w-4xl ki maarindhi */}
      <div className="bg-[#202123] w-full max-w-4xl p-6 rounded-xl shadow-2xl">
        
        {/* Logo and Title Area */}
        <div className="flex items-center justify-center mb-6 border-b border-gray-700 pb-4">
          
          {/* Custom PII Mask Shield/Logo */}
          <svg className="w-8 h-8 text-green-500 mr-3 flex-shrink-0 transform rotate-12" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 12l2 2 4-4m5.617-4.223a1.996 1.996 0 00-2.454-.254L7 11.235V17h6.765l-8.626-8.626a1.996 1.996 0 00-.254 2.454l4.606 4.606A1.996 1.996 0 0012 17.75v3.25h1.25a1.996 1.996 0 002.454.254l4.606-4.606a1.996 1.996 0 00.254-2.454z"/>
          </svg>
          
          <h1 className="text-3xl font-extrabold text-white tracking-wider">
            PII <span className="text-green-500">MASK</span> CHAT
          </h1>
        </div>
        
        <Chat />
      </div>
    </div>
  )
}

export default App