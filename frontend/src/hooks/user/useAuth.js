
import { loginAPI, registerAPI, verifyTokenAPI } from "../../api";
import {useAuthContext} from "../../context";

export const useLogin = () => {
    const { setUser } = useAuthContext();

    const login = async (credentials) => {
        const data = await loginAPI(credentials); // { access_token, user: {id, username} }
        localStorage.setItem("token", data.access_token);
        console.log(data.user)
        setUser(data.user);
    };

    return { login };
};

export const useRegister = () => {

    const register = async (userData, onSuccess) => {
        await registerAPI(userData); // только регистрация, без логина
        if (onSuccess) onSuccess(); // вызываем callback, чтобы переключить форму на логин
    };

    return { register };
};

export const useLogout = () => {
    const { setUser } = useAuthContext();

    const logout = () => {
        localStorage.removeItem("token");
        setUser(null);
    };

    return { logout };
};

export const useVerifyToken = () => {
    const { setUser } = useAuthContext();

    const verifyToken = async () => {
        const token = localStorage.getItem("token");
        if (!token) return false;
        try {
            const userData = await verifyTokenAPI(token); // { id, username }
            setUser(userData);
            return true;
        } catch (err) {
            setUser(null);
            localStorage.removeItem("token");
            return false;
        }
    };

    return { verifyToken };
};
