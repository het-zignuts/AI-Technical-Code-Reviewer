def merge_outputs(chunks):
    final_output={
        "summary": "",
        "potential_bugs": [],
        "improvement_suggestions": [],
        "security_considerations": [],
        "code_readbility": [],
    }
    for chunk in chunks:
        chunk=chunk.model_dump()
        for k, v in chunk.items():
            if k=="summary":
                final_output["summary"]+=f'{chunk["summary"]}'
                continue
            final_output[k].extend(chunk[k])
    return final_output