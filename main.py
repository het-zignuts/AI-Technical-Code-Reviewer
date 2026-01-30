import sys
import json
from langchain_file import chain
from chunking import get_code_chunks
from merging import merge_outputs

def main():
    print("AI Technical Code Reviewer ===>")
    while True:
        print("Enter the code: ")
        code=sys.stdin.read()
        print("code recieved: ")
        print(code)
        code_chunks=get_code_chunks(code)
        chunk_reviews=[]
        for chunk in code_chunks:
            review_response=chain.invoke({"code": chunk})
            chunk_reviews.append(review_response)
        final_review=merge_outputs(chunk_reviews)
        print(json.dumps(final_review, indent=2))
        ans=input("\n Do you want to continue(y/n): ")
        if(ans=='n'):
            break
main()