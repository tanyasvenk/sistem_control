import React from "react";
import { Typography, Form, Input, Button, Checkbox, message } from "antd";
import { UserOutlined, LockOutlined } from "@ant-design/icons";
import Logo from "./Logo";
import { useLogin } from "../hooks/user/useAuth";

const LoginForm = ({ switchToRegister }) => {
    const { login } = useLogin();

    const handleLogin = async (values) => {
        try {
            await login(values); // { email, password }
            message.success("Вы успешно вошли!");
            // здесь можно сделать редирект или закрыть модальное окно
        } catch (err) {
            message.error(err.response?.data?.detail || "Ошибка при входе");
        }
    };

    return (
        <>
            <Logo width={200} height={100} />
            <Typography.Title level={3}>Вход в аккаунт</Typography.Title>
            <Form
                name="login"
                initialValues={{ remember: true }}
                onFinish={handleLogin}
                layout="vertical"
            >
                <Form.Item
                    name="email"
                    label="Почта"
                    rules={[{ required: true, message: "Введите имя пользователя!" }]}
                >
                    <Input prefix={<UserOutlined />} placeholder="Имя пользователя" />
                </Form.Item>

                <Form.Item
                    name="password"
                    label="Пароль"
                    rules={[{ required: true, message: "Введите пароль!" }]}
                >
                    <Input.Password prefix={<LockOutlined />} placeholder="Пароль" />
                </Form.Item>

                <Form.Item>
                    <Checkbox>Запомнить меня</Checkbox>
                </Form.Item>

                <Form.Item>
                    <Button type="primary" htmlType="submit" block>
                        Войти
                    </Button>
                    <div style={{ marginTop: 10 }}>
                        Нет аккаунта?{" "}
                        <Button type="link" onClick={switchToRegister}>
                            Зарегистрируйся
                        </Button>
                    </div>
                </Form.Item>
            </Form>
        </>
    );
};

export default LoginForm;
