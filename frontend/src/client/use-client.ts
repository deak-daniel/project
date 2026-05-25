import { useContext, useEffect, useState } from "react";
import { ClientContext } from "./client-context";
import type { ClientState } from "./types";
import { EMPTY_STATE } from "./client";

export function useClient() {
  const client = useContext(ClientContext);
  const [clientState, setClientState] = useState<ClientState>(EMPTY_STATE);
  useEffect(() => {
    const subscription = client.observable?.subscribe((value) =>
      setClientState((prev) => {
        return { ...prev, data: [...value.data] };
      }),
    );
    console.log('useClient hook: client changed, new client: ', clientState);
    return () => subscription?.unsubscribe()
  }, [client]);

  return clientState
}
