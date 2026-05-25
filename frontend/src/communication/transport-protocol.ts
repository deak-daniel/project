import type { HouseViewModel, ModelResponse } from "../client/types";
import { Subject } from "rxjs";

export interface ITranpsortProtocol {
    send(endpoint: string, data: HouseViewModel): void;
    observable: Subject<ModelResponse>
}