import { useState } from 'react'
import SimpleInputs from "./components/SimpleInputs"

function App() {
    const [registerData, setRegisterData] = useState(null);
    const [loginData, setLoginData] = useState(null);
    const [accountData, setAccountData] = useState(null)
    const [OtherAccountData, setOtherAccountData] = useState(null)
    const [allAccountsData, setallAccountsData] = useState(null)
    const [patchData, setpatchData] = useState(null)
    const [deleteData, setDeleteData] = useState(null)
    

    async function register(name, password) {
        const response = await fetch(
            "http://localhost:8001/api/users/post/register/", {
                method: "POST",
                credentials: "include",
                headers: {"Content-Type": "application/json"},
                body: JSON.stringify({ name, password })
            }
        );

        setRegisterData(await response.json());
    }

    async function login(name, password) {
        const response = await fetch(
            "http://localhost:8001/api/users/post/login/", {
                method: "POST",
                credentials: "include",
                headers: {"Content-Type": "application/json"},
                body: JSON.stringify({ name, password })
            }
        );

        setLoginData(await response.json());
    }

    async function getAboutMe() {
        const response = await fetch(
            "http://localhost:8001/api/users/me", {
                method: "GET",
                credentials: "include"
            }
        );

        setAccountData(await response.json());
    }

    async function getAbout(value) {
        if (!value) {return null}
        const response = await fetch(
            `http://localhost:8001/api/users/${value}`, {
                method: "GET"
            }
        );

        setOtherAccountData(await response.json());
    }

    async function getAll() {
        const response = await fetch(
            `http://localhost:8001/api/users/`, {
                method: "GET"
            }
        );

        setallAccountsData(await response.json());
    }

    async function patch(name, password) {
        const response = await fetch(
            "http://localhost:8001/api/users/", {
                method: "PATCH",
                credentials: "include",
                headers: {"Content-Type": "application/json"},
                body: JSON.stringify({ name, password })
            }
        );
        setpatchData(await response.json());
    }

    async function deleteAccount(deletingWhat) {
        const response = await fetch(
            `http://localhost:8001/api/users/d/${deletingWhat}`, {
                method: "DELETE",
                credentials: "include"
            }
        );
        if (response.status === 204){
            setDeleteData({success: true});
        } else {
            setDeleteData(await response.json())
        }
    }

    return (
      <>
        <div style={{
            width: "400px",
            margin: "0 auto",
            display: "flex",
            flexDirection: "column",
            gap: "10px"
        }}>
            <h1>register</h1>
            <SimpleInputs
                onClick={register}
                data={registerData}
                buttonText="Register"
            />
            <h1>login</h1>
            <SimpleInputs
                onClick={login}
                data={loginData}
                buttonText="Login"
            />
            <div>
                <h1>get about me</h1>
                <button onClick={() => getAboutMe()}>Enter</button>
                {accountData && <div>{JSON.stringify(accountData)}</div>}
            </div>
            <div>
                <h1>get</h1>
                <SimpleInputs
                    twoInputs={false}
                    onClick={getAbout}
                    data={OtherAccountData}
                />
            </div>
            <div>
                <h1>get all</h1>
                <button onClick={() => getAll()}>Enter</button>
                {allAccountsData && <div>{JSON.stringify(allAccountsData)}</div>}
            </div>
            <div>
                <h1>patch</h1>
                <SimpleInputs
                    onClick={patch}
                    data={patchData}
                    buttonText="Patch"
                />
            </div>
            <div>
                <h1>delete</h1>
                <SimpleInputs
                    onClick={deleteAccount}
                    twoInputs={false}
                    data={deleteData}
                    buttonText="Delete"
                />
            </div>
        </div>
      </>
    )
}

export default App