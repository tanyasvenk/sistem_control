import React from 'react';
import AppLayout from "./components/AppLayout";
import AppRouter from "./components/AppRouter";

const App = () => {
    return (
        <div>
            <AppLayout>
                <AppRouter/>
            </AppLayout>
        </div>
    );
};

export default App;