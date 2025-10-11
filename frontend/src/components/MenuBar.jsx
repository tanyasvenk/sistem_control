import React from 'react';
import { Menu, theme as antdTheme } from "antd";
import { useNavigate, useLocation } from "react-router-dom";

const menuItems = [
    { key: '/defects', label: 'Дефекты' },
    { key: '/tasks', label: 'Задачи' },
    { key: '/history', label: 'История' },
];

const MenuBar = () => {
    const { token } = antdTheme.useToken();
    const navigate = useNavigate();
    const location = useLocation();

    const handleClick = (e) => {
        navigate(e.key);
    };

    return (
        <Menu
            mode="horizontal"
            selectedKeys={[location.pathname]} // подсветка текущей страницы
            onClick={handleClick}             // переход по клику
            items={menuItems}
            style={{
                background: token.colorPrimary,
                display: "flex",
                justifyContent: "center",
                borderBottom: "none",
                fontFamily: token.fontFamily,
            }}
        />
    );
};

export default MenuBar;
