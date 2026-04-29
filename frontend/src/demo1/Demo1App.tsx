import { Navigate, Route, Routes } from 'react-router-dom'
import './Demo1App.css'

import { SimpleContactsView } from './views/SimpleContactsView'

const Demo1App = () => {
  return (
    <>
      <main className='demo1-main-content'>
        <Routes>
          <Route path='/' element={<SimpleContactsView />} />
          <Route path='/' element={<Navigate to='/' />} />
        </Routes>
      </main>
    </>
  )
}

export default Demo1App
