import { createContext } from "react";
import { Client } from "./client";
import { HttpTransport } from "../communication/http";

export const ClientContext = createContext<Client>(new Client(new HttpTransport('http://127.0.0.1:8000')))
