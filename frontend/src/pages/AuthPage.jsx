import React, { useState } from 'react';
import { Card } from 'antd';
import LoginForm from '../components/LoginForm';
import RegisterForm from '../components/RegisterForm';

const AuthPage = () => {
    const [isLogin, setIsLogin] = useState(true);

    return (
        <div style={{
            display: 'flex',
            justifyContent: 'center',
            alignItems: 'center',
            height: '100vh',
            background: '#f0f2f5',
        }}>
            <Card style={{ padding: 24, width: 400, textAlign: 'center' }}>
                {isLogin ? (
                    <LoginForm switchToRegister={() => setIsLogin(false)} />
                ) : (
                    <RegisterForm switchToLogin={() => setIsLogin(true)} />
                )}
            </Card>
        </div>
    );
};

export default AuthPage;
