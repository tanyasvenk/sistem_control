import React from 'react';
import { Layout } from "antd";
import { useLocation } from "react-router-dom";
import ToolBar from "./ToolBar";
import MenuBar from "./MenuBar";

const AppLayout = ({ children }) => {
    const location = useLocation();

    const noLayoutPaths = ["/auth"];

    if (noLayoutPaths.includes(location.pathname)) {
        return <>{children}</>;
    }

    return (
        <Layout>
            <ToolBar />
            <MenuBar />
            {children}
        </Layout>
    );
};

export default AppLayout;
