from dotenv import load_dotenv
import os
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

def main():
    print("Hello from langchain-course!")
    print(os.getenv("OPENAI_API_KEY"))
    information = """
    The Rise of Vijay: From Cinematic Titan to Political LeaderVijay, born Joseph Vijay Chandrasekhar on June 22, 1974, stands as one of the most transformative figures in the contemporary history of Tamil Nadu. Widely recognized by his moniker "Thalapathy" (Commander), his life is a compelling narrative of evolution, moving from the glittering heights of Indian cinema to the peak of state governance. His recent ascension as the Chief Minister of Tamil Nadu marks a monumental shift in the region's political landscape, breaking a decades-old political duopoly and establishing a new era centered on social justice and youth empowerment.Early Life and Cinematic EvolutionBorn in Chennai to a family deeply embedded in the film industry—his father S.A. Chandrasekhar being a prominent director and his mother Shobha a playback singer—Vijay’s path seemed predetermined. However, his journey was shaped by personal resilience. The tragic loss of his younger sister, Vidhya, during his childhood profoundly grounded him, influencing his quiet demeanor off-screen. Though he enrolled at Loyola College to study Visual Communications, he chose to withdraw early to dedicate himself entirely to acting.Vijay’s cinematic career spanned over three decades and sixty-nine films, transitioning through three distinct phases:The Romantic Lead (1992–2002): Starting with his lead debut in Naalaiya Theerpu, Vijay initially built a massive following among families and youth through soft, romantic blockbusters like Poove Unakkaga and Kadhalukku Mariyadhai.The Masala Action Hero (2003–2011): The release of Thirumalai and the historic success of Ghilli—which became the first Tamil film to breach the fifty-crore mark domestically—redefined him as an unbeatable action star. His infectious dance moves, punch dialogues, and charismatic screen presence turned him into a box-office phenomenon.The Socially Conscious Icon (2012–2026): In his later career, Vijay consciously aligned his scripts with social and political themes. Blockbusters like Thuppakki, Kaththi, Mersal, and Leo positioned him as a voice for the common citizen against systemic corruption.He took his final bow from cinema with his sixty-ninth film, Jana Nayagan, securing his legacy as one of the highest-paid actors in Indian history before fully committing to public service.Political Transformation and IdeologyVijay’s transition into politics was a meticulously calculated journey that began through his fan club network, Vijay Makkal Iyakkam, which carried out grassroots social work for years. In 2024, he officially launched his political party, Tamilaga Vettri Kazhagam (TVK). The party instantly struck a chord with the electorate, gathering an immense foundational membership of over fifteen million people.The ideological foundation of the TVK is anchored in secular social justice, absolute egalitarianism, and a fierce rejection of divisive, religion-based politics. Citing progressive thinkers like B.R. Ambedkar and Periyar as his guiding structural icons, Vijay positioned his party as an alternative to the traditional Dravidian heavyweights, the DMK and the AIADMK.The 2026 Election and Chief MinistershipThe 2026 Tamil Nadu Legislative Assembly elections proved to be a historic turning point. Running a high-energy campaign focused on transparency and structural reform, Vijay contested from two constituencies, Perambur and Trichy East, winning both convincingly. The TVK disrupted all traditional political projections by securing 108 seats. By forming a stable coalition with the Indian National Congress and gaining outside support from key regional allies, Vijay successfully formed the government. On May 10, 2026, he was officially sworn in as the 9th Chief Minister of Tamil Nadu.As Chief Minister, Vijay faces the monumental task of governing one of India's most economically and socially progressive states. Politically, he has drawn sharp lines, identifying the BJP as his ideological opponent and the DMK as his primary administrative rival. His immediate policy roadmap centers heavily on absolute zero-tolerance for drug abuse, the implementation of robust women's safety measures, administrative transparency, and safeguarding state rights. From a beloved entertainer to the administrative leader of millions, Vijay's journey reflects a unique fusion of cultural stardom and democratic leadership, charting a new destination for the future of Tamil Nadu.
    """

    summary_template = """
    given the informantion: {information} about the person:
    1. create a short summary in a single line
    2. give me two highlights in a single line
    """
    summary_prompt = PromptTemplate(
        template=summary_template,
        input_variables=["information"]
    )

    # llm=ChatOpenAI(
    #     model="gpt-5-mini",
    #     temperature=0,
    # )

    llm=ChatGoogleGenerativeAI(temperature = 0.9, model="gemini-2.5-flash")

    chain=summary_prompt | llm 
    summary=chain.invoke({"information":information})

    print("summary",summary)
    

    
if __name__ == "__main__":
    main()
