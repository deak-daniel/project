import { useContext } from "react";
import { ClientContext } from "./client-context";

export function ClientProvider({ children }: { children: React.ReactNode }) {
    const client = useContext(ClientContext)
    return (
        <ClientContext.Provider value={client}>
            {children}
        </ClientContext.Provider>
    )
}