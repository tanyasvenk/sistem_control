import React from "react";
import { Typography, Form, Input, Button, message } from "antd";
import { UserOutlined, LockOutlined, MailOutlined } from "@ant-design/icons";
import Logo from "./Logo";
import { useRegister } from "../hooks/user/useAuth";

const RegisterForm = ({ switchToLogin }) => {
    const { register } = useRegister();

    const handleRegister = async (values) => {
        try {
            await register(values); // { username, email, password }
            message.success("Регистрация прошла успешно!");
            // после регистрации можно сразу перейти на страницу логина
            switchToLogin();
        } catch (err) {
            message.error(err.response?.data?.detail || "Ошибка при регистрации");
        }
    };

    return (
        <>
            <Logo width={200} height={100} />
            <Typography.Title level={3}>Регистрация</Typography.Title>
            <Form name="register" onFinish={handleRegister} layout="vertical">
                <Form.Item
                    name="username"
                    label="Имя пользователя"
                    rules={[{ required: true, message: "Введите имя пользователя!" }]}
                >
                    <Input prefix={<UserOutlined />} placeholder="Имя пользователя" />
                </Form.Item>

                <Form.Item
                    name="email"
                    label="Email"
                    rules={[{ required: true, message: "Введите email!" }]}
                >
                    <Input prefix={<MailOutlined />} placeholder="Email" />
                </Form.Item>

                <Form.Item
                    name="password"
                    label="Пароль"
                    rules={[{ required: true, message: "Введите пароль!" }]}
                >
                    <Input.Password prefix={<LockOutlined />} placeholder="Пароль" />
                </Form.Item>

                <Form.Item
                    name="confirm"
                    label="Подтвердите пароль"
                    dependencies={["password"]}
                    rules={[
                        { required: true, message: "Подтвердите пароль!" },
                        ({ getFieldValue }) => ({
                            validator(_, value) {
                                if (!value || getFieldValue("password") === value) {
                                    return Promise.resolve();
                                }
                                return Promise.reject("Пароли не совпадают!");
                            },
                        }),
                    ]}
                >
                    <Input.Password
                        prefix={<LockOutlined />}
                        placeholder="Подтвердите пароль"
                    />
                </Form.Item>

                <Form.Item>
                    <Button type="primary" htmlType="submit" block>
                        Зарегистрироваться
                    </Button>
                    <div style={{ marginTop: 10 }}>
                        Уже есть аккаунт?{" "}
                        <Button type="link" onClick={switchToLogin}>
                            Войти
                        </Button>
                    </div>
                </Form.Item>
            </Form>
        </>
    );
};

export default RegisterForm;
