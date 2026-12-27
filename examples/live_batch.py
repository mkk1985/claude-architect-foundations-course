"""Optional billable batch example; run only with explicit --submit."""
import argparse, os
def main():
    p = argparse.ArgumentParser()
    p.add_argument("--submit", action="store_true")
    p.add_argument("--retrieve")
    a = p.parse_args()
    if not a.submit and not a.retrieve:
        print("Dry run: 2 synthetic requests. Pass --submit to incur API cost."); return
    from anthropic import Anthropic
    client = Anthropic()
    if a.submit:
        model = os.environ["ANTHROPIC_MODEL"]
        items = [{"custom_id":f"receipt-{i}", "params":{"model":model,"max_tokens":100,
                 "messages":[{"role":"user","content":f"Summarize synthetic receipt {i}: USD 25."}]}} for i in (1,2)]
        print(client.messages.batches.create(requests=items).id)
    else:
        batch = client.messages.batches.retrieve(a.retrieve)
        print("Batch status:", batch.processing_status)
        if batch.processing_status == "ended":
            for item in client.messages.batches.results(a.retrieve):
                print(item.custom_id, item.result.type) # Requeue only failed IDs after reviewing error.

if __name__ == "__main__": main()
