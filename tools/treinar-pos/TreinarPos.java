import opennlp.tools.postag.*;
import opennlp.tools.util.*;
import java.io.*;
import java.nio.charset.StandardCharsets;
public class TreinarPos{public static void main(String[]a)throws Exception{
 ObjectStream<String> lines=new PlainTextByLineStream(new MarkableFileInputStreamFactory(new File(a[0])),StandardCharsets.UTF_8);
 ObjectStream<POSSample> samples=new WordTagSampleStream(lines);
 TrainingParameters p=new TrainingParameters();
 p.put(TrainingParameters.ITERATIONS_PARAM,100);
 p.put(TrainingParameters.CUTOFF_PARAM,5);
 POSModel m=POSTaggerME.train("pt",samples,p,new POSTaggerFactory());
 try(OutputStream o=new BufferedOutputStream(new FileOutputStream(a[1]))){m.serialize(o);}
 System.out.println("trained");
}}
