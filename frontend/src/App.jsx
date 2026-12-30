import React, {useEffect, useState } from 'react'
import axios from 'axios'
function App() {
  const [books, setBooks] = useState([])
  useEffect(() => {
    fetchBooks()
  }, [])
    const fetchBooks = async () => {
      try {
        const {data} = await axios.get('http://127.0.0.1:8000/api/books/')
        setBooks(data)
      } catch (error) {
        console.log(error)
      }
    }
  return (
    <div>
      <h1 className="title">Books</h1>
      {books.map((book) =><div key={book.id}>
        <h2>{book.name}</h2>
        <p>{book.author}</p>
        <p>{book.price}</p>
        </div>)}
    </div>
  )
}

export default App
