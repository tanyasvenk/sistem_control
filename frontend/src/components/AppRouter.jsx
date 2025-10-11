import { useAuthContext } from "../context";
import {privateRoutes, publicRoutes} from "../router/routes";
import {Navigate, Route, Routes} from "react-router-dom";

const AppRouter = () => {
    const { isAuth } = useAuthContext();

    return (
        <Routes>
            {isAuth
                ? privateRoutes.map(route => (
                    <Route key={route.path} path={route.path} element={route.element} />
                ))
                : publicRoutes.map(route => (
                    <Route key={route.path} path={route.path} element={route.element} />
                ))
            }

            <Route path="*" element={<Navigate to={isAuth ? "/profile" : "/auth"} replace />} />
        </Routes>
    );
};

export default AppRouter;
