import React from 'react'

const Card = (probs) => {
  const {id,title,image,author,descriptiom,category} = probs.data
  return (
    <>
     
      {/* Card 1 */}
      <div className="bg-white rounded-2xl shadow-md overflow-hidden hover:shadow-lg transition duration-300">
        <div className="overflow-hidden">
          <img
            src={image}
            alt={title}
            className="w-full h-48 object-cover transform hover:scale-105 transition duration-300"
          />
        </div>
        <div className="p-5">
          <span className="text-xs font-medium text-blue-600 bg-blue-100 px-2 py-1 rounded">
            {category}
          </span>
          <h3 className="mt-3 text-xl font-bold text-gray-900 hover:text-blue-600 cursor-pointer">
            {title}
          </h3>
          <p className="mt-2 text-gray-600 text-sm">
            {descriptiom}
          </p>
          <div className="mt-5 flex items-center gap-3">
            <img
              src="https://randomuser.me/api/portraits/women/44.jpg"
              alt="Sophia"
              className="w-10 h-10 rounded-full object-cover"
            />
            <div>
              <p className="text-sm font-semibold text-gray-900">{author}</p>
              <p className="text-xs text-gray-500">Sep 2, 2023 • 8 min read</p>
            </div>
          </div>
        </div>
      </div>

    


 
    </>
  )
}

export default Card