import { Subject } from "rxjs";
import type { HouseViewModel, ModelResponse } from "../client";
import type { ITranpsortProtocol } from "./transport-protocol";

export class HttpTransport implements ITranpsortProtocol {
  private baseUrl?: string;
  public observable: Subject<ModelResponse>;
  constructor(baseUrl: string) {
    this.baseUrl = baseUrl;
    this.observable = new Subject<ModelResponse>();
  }

  async send(endpoint: string, data: HouseViewModel): Promise<void> {
    const headers = new Headers();
    headers.append('Content-Type', 'application/json');
    headers.append('accept', 'application/json');
    const response = await fetch(this.baseUrl + endpoint, {
      headers: headers,
      body: JSON.stringify(data),
      method: "POST",
    });
    if (response.ok) {
      const parsed = await response.json();
      this.observable.next(parsed as ModelResponse);
    }
  }
}
