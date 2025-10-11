import { useState, useEffect } from "react";
import { fetchHistory } from "../../api/defect";

export const useHistory = () => {
    const [history, setHistory] = useState([]);
    const [loading, setLoading] = useState(false);

    const loadHistory = async () => {
        setLoading(true);
        try {
            const data = await fetchHistory();
            setHistory(data);
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => {
        loadHistory();
    }, []);

    return { history, loading, reload: loadHistory };
};