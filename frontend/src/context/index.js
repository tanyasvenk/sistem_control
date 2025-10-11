import React, {createContext, useContext, useEffect, useState} from "react";
import {verifyTokenAPI} from "../api";

const AuthContext = createContext(null);

export const AuthProvider = ({ children }) => {
    const [user, setUser] = useState(null); // { id, username }

    const isAuth = !!user;


    useEffect(() => {
        const checkToken = async () => {
            const token = localStorage.getItem("token");
            if (!token) return;
            try {
                const userData = await verifyTokenAPI(token);
                console.log(userData)
                setUser(userData);
            } catch {
                setUser(null);
                localStorage.removeItem("token");
            }
        };
        checkToken();
    }, []);

    return (
        <AuthContext.Provider value={{ user, setUser, isAuth }}>
            {children}
        </AuthContext.Provider>
    );
};

export const useAuthContext = () => useContext(AuthContext);
