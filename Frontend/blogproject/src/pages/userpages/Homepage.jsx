import React from 'react'
import Carousel from '../../components/usercomponents/Carousel'
import Card from '../../components/usercomponents/Card'
import axios from 'axios'
import { useEffect,useState } from 'react'

const Homepage = () => {
    const[blog,setBlog]=useState([])

    useEffect(()=>{
        axios.get('http://127.0.0.1:8000/listblog/')
        .then(res=>setBlog(res.data))
        .catch(err=>console.log(err))
    },[])
  return (
    <>
    <Carousel/>
    <h2 className='mt-3 text-center text-4xl font-extrabold text-gray-800 mb-12'>ALL BLOGS</h2>
    <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6 p-6">
        {blog.map((b,i)=>(
            <Card data={b} key={i}/>
        ))}
  

    </div>
    </>
  )
}

export default Homepage