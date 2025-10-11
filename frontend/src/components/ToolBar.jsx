import React from 'react';
import {Layout, Avatar} from "antd";
import { UserOutlined } from "@ant-design/icons";
import Logo from "./Logo";


const { Header } = Layout;


const ToolBar = () => {

    const boxStyle = { display: 'flex', alignItems: 'center', justifyContent: 'space-between', padding: '5px 0 0 0' };

    return (
        <Header>
            <div style={boxStyle}>
                <Logo />
                <Avatar size="large" icon={<UserOutlined />} style={{ backgroundColor: '#001686', color: '#fff' }}/>
            </div>
        </Header>
    );
};


export default ToolBar;
