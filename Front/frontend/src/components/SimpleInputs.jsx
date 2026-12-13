import { useState } from "react"

export default function SimpleInputs ({onClick, data, twoInputs = true, buttonText = "Enter"}) {
  const [name, setName] = useState("");
  const [password, setPassword] = useState("");

  return (
  <>
      <div>
          <input
              value={name}
              type="text"
              placeholder="Name"
              onChange={e => e.target.value && setName(e.target.value)}
          />
          {twoInputs && (<input
              value={password}
              type="password"
              placeholder="Password"
              onChange={e => e.target.value && setPassword(e.target.value)}
          />)}
          <button onClick={() => onClick(name, password)}>{buttonText}</button>
          {data && <div>{JSON.stringify(data)}</div>}
      </div>
  </>
  )
}