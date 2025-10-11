// src/components/HistoryTable.jsx
import React, { useEffect, useState } from "react";
import { Table, Input, Button, Space } from "antd";
import { SearchOutlined } from "@ant-design/icons";
import { getHistoryAPI } from "../api/defect"; // API для получения истории

const HistoryTable = () => {
    const [data, setData] = useState([]);
    const [loading, setLoading] = useState(false);

    const fetchHistory = async () => {
        setLoading(true);
        try {
            const result = await getHistoryAPI();
            setData(result);
        } catch (err) {
            console.error(err);
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        fetchHistory();
    }, []);

    const getColumnSearchProps = (dataIndex, placeholder) => ({
        filterDropdown: ({ setSelectedKeys, selectedKeys, confirm, clearFilters }) => (
            <div style={{ padding: 8 }}>
                <Input
                    placeholder={`Поиск ${placeholder}`}
                    value={selectedKeys[0]}
                    onChange={e => setSelectedKeys(e.target.value ? [e.target.value] : [])}
                    onPressEnter={() => confirm()}
                    style={{ marginBottom: 8, display: 'block' }}
                />
                <Space>
                    <Button
                        type="primary"
                        onClick={() => confirm()}
                        icon={<SearchOutlined />}
                        size="small"
                        style={{ width: 90 }}
                    >
                        Поиск
                    </Button>
                    <Button onClick={() => { clearFilters(); confirm(); }} size="small" style={{ width: 90 }}>
                        Сброс
                    </Button>
                </Space>
            </div>
        ),
        filterIcon: filtered => <SearchOutlined style={{ color: filtered ? '#1890ff' : undefined }} />,
        onFilter: (value, record) =>
            record[dataIndex]
                ? record[dataIndex].toString().toLowerCase().includes(value.toLowerCase())
                : false,
    });

    const columns = [
        {
            title: "Проект",
            dataIndex: "project_name",
            key: "project_name",
            ...getColumnSearchProps("project_name", "Проект"),
        },
        {
            title: "Дефект",
            dataIndex: "defect_name",
            key: "defect_name",
            ...getColumnSearchProps("defect_name", "Дефект"),
        },
        {
            title: "Изменение",
            dataIndex: "change",
            key: "change",
            ...getColumnSearchProps("change", "Изменение"),
        },
        {
            title: "Пользователь",
            dataIndex: "user_name",
            key: "user_name",
            ...getColumnSearchProps("user_name", "Пользователь"),
        },
        {
            title: "Дата изменения",
            dataIndex: "date",
            key: "date",
            sorter: (a, b) => new Date(a.date) - new Date(b.date),
            render: date => new Date(date).toLocaleString(),
        },
    ];

    return (
        <Table
            columns={columns}
            dataSource={data}
            loading={loading}
            rowKey="id"
            pagination={{ pageSize: 10 }}
        />
    );
};

export default HistoryTable;
