import React from 'react'
import { BrowserRouter, Routes, Route } from 'react-router-dom'
import Layout from './components/usercomponents/Layout'
import Homepage from './pages/userpages/Homepage'
import AdminHeader from './components/admincomponents/usercomponents/AdminHeader'
import AdminDashboard from './pages/adminpages/AdminDashboard'
import AddBlog from './pages/adminpages/AddBlog'

const Myroutes = () => {
  return (
    <>
    <BrowserRouter>
        <Routes>
            {/* normal user */}

        <Route path='/' element={<Layout/>}>
        <Route index element={<Homepage/>}/>

        </Route>

        <Route path='/admin/' element={<AdminHeader/>}>
        <Route index element={<AdminDashboard/>}/>
        <Route path='addblog' element={<AddBlog/>}/>
        
        </Route>

        </Routes>
    </BrowserRouter>
    </>
  )
}

export default Myroutes