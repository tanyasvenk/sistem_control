import React from 'react';
import {Menu, theme as antdTheme} from "antd";

const menuItems = [
    { key: '/defects', label: 'Дефекты' },
    { key: '/tasks', label: 'Задачи' },
    { key: '/history', label: 'История' },
];

const MenuBar = () => {
    const { token } = antdTheme.useToken();
    return (
        <Menu
            mode="horizontal"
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