import { Subject } from "rxjs";
import type { ITranpsortProtocol } from "../communication/transport-protocol";
import type { ClientState, HouseViewModel } from "./types";

export const EMPTY_STATE: ClientState = {
  data: [],
};

export class Client {
  private transport?: ITranpsortProtocol;
  public observable: Subject<ClientState>;
  public clientState: ClientState = EMPTY_STATE;
  constructor(transportProtocol: ITranpsortProtocol) {
    this.transport = transportProtocol;
    this.observable = new Subject<ClientState>();
    this.transport.observable.subscribe(
      (data) => {
        this.clientState = { data: [...this.clientState.data, { house: data.input_data, response: data }] };
        this.observable.next(this.clientState);
      },
    );
  }

  send(house: HouseViewModel) {
    this.transport?.send("/model/predict", house);
  }
}
