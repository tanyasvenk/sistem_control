import React from 'react';
import {Content} from "antd/es/layout/layout";
import {theme as antdTheme} from "antd";

const ContentSpace = (children) => {
    const { token } = antdTheme.useToken();
    return (
        <Content style={{ padding: '24px 48px', marginTop: 16 }}>
            <div
                style={{
                    background: token.colorBgContainer,
                    minHeight: 280,
                    padding: 24,
                    borderRadius: token.borderRadiusLG || 8,
                    fontFamily: token.fontFamily,
                }}
            >
                {children}
            </div>
        </Content>
    );
};

export default ContentSpace;