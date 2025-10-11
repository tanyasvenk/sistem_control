import AuthPage from "../pages/AuthPage";
import HistoryPage from "../pages/HistoryPage";


export const privateRoutes = [

    {
        path: "/history", element: <HistoryPage/>
    }
]

export const publicRoutes = [
    {
        path: "/auth", element: <AuthPage/>
    }

]